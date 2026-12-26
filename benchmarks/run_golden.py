import tarfile
from pathlib import Path

from bench_utils import all_segmenters
from EN_GOLDEN_DATA import GOLDEN_EN_RULES_TEST_CASES
from rich import box
from rich.console import Console
from rich.table import Table
from scorer import evaluate_segmentation

console = Console(width=120)

BENCH_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BENCH_DIR.parent
GENIA_XML_PATH = BENCH_DIR / "genia_abstract.xml"
GENIA_TAR_NAME = "GENIAcorpus3.02.tgz"
GENIA_TAR_MEMBER = "GENIA_term_3.02/GENIAcorpus3.02.xml"
GENIA_URL = (
    "https://www.nactem.ac.uk/GENIA/current/GENIA-corpus/Term/"
    "GENIAcorpus3.02.tgz"
)


def _score_color(pct: float) -> str:
    if pct > 80:
        return "green"
    if pct > 60:
        return "yellow"
    return "red"


def _evaluate_segmenter(seg, cases):
    """Evaluate a segmenter against golden test cases.

    Returns a dict with:
        passed, total, pct, failures, tp, fp, fn, precision, recall, f1
    """
    passed = 0
    total = len(cases)
    failures = []
    tp = fp = fn = 0
    for input_text, expected in cases:
        try:
            result = [s.strip() for s in seg.segment(input_text)]
        except Exception as e:
            result = [f"<ERROR: {e}>"]
        if result == expected:
            passed += 1
        else:
            failures.append((input_text, expected, result))
        counts = evaluate_segmentation(result, expected)
        tp += counts["tp"]
        fp += counts["fp"]
        fn += counts["fn"]

    pct = passed / total * 100 if total > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (
        2 * (precision * recall) / (precision + recall)
        if (precision + recall) > 0
        else 0.0
    )

    return {
        "passed": passed,
        "total": total,
        "pct": pct,
        "failures": failures,
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def _evaluate_library(name, seg, cases):
    """Evaluate one library and attach its name to the result dict."""
    result = _evaluate_segmenter(seg, cases)
    result["name"] = name
    return result


def _print_result_line(name, result, show_failures=False):
    """Print a single library's summary line to the console."""
    console.print(
        f"{name:20s} {result['passed']:2d}/{result['total']} "
        f"({result['pct']:5.1f}%)",
        end="",
    )
    console.print(
        f"  P:{result['precision']:5.1%} R:{result['recall']:5.1%} "
        f"F1:{result['f1']:5.1%}",
        end="",
    )
    if show_failures:
        if result["failures"]:
            shortest_failure = min(result["failures"], key=lambda f: len(f[0]))
            console.print(f"  worst: {shortest_failure[0][:60]!r}")
        else:
            console.print("  Perfect!")
    else:
        console.print()


def _build_summary_table(report, title, title_style):
    """Render a summary table sorted by accuracy (highest first)."""
    table = Table(title=title, box=box.ROUNDED, title_style=title_style)
    table.add_column("Library", style="cyan")
    table.add_column("Passed", justify="right")
    table.add_column("Exact Match", justify="right")
    table.add_column("Precision", justify="right")
    table.add_column("Recall", justify="right")
    table.add_column("F1", justify="right")
    table.add_column("TP", justify="right")
    table.add_column("FP", justify="right")
    table.add_column("FN", justify="right")

    for r in sorted(report, key=lambda x: -x["pct"]):
        color = _score_color(r["pct"])
        precision_color = _score_color(r["precision"] * 100)
        recall_color = _score_color(r["recall"] * 100)
        f1_color = _score_color(r["f1"] * 100)
        table.add_row(
            r["name"],
            f"[{color}]{r['passed']:2d}/{r['total']}[/{color}]",
            f"[{color}]{r['pct']:5.1f}%[/{color}]",
            f"[{precision_color}]{r['precision']:5.1%}[/{precision_color}]",
            f"[{recall_color}]{r['recall']:5.1%}[/{recall_color}]",
            f"[{f1_color}]{r['f1']:5.1%}[/{f1_color}]",
            str(r["tp"]),
            str(r["fp"]),
            str(r["fn"]),
        )
    return table


def _looks_like_genia_xml(path: Path) -> bool:
    """Quick check that a file is a real GENIA XML corpus, not empty/HTML."""
    try:
        if path.stat().st_size == 0:
            return False
        with path.open("rb") as f:
            head = f.read(4096)
        return b"<article>" in head or b"<article " in head
    except OSError:
        return False


def _extract_genia_tar(tar_path: Path) -> Path | None:
    """Extract the GENIA XML from a local tarball into benchmarks/."""
    tmp_path = GENIA_XML_PATH.with_name(GENIA_XML_PATH.name + ".tmp")
    try:
        with tarfile.open(tar_path, "r:gz") as tf:
            member = tf.getmember(GENIA_TAR_MEMBER)
            source = tf.extractfile(member)
            if source is None:
                raise KeyError(f"{GENIA_TAR_MEMBER} is not a regular file")
            with tmp_path.open("wb") as dest:
                dest.write(source.read())
        tmp_path.replace(GENIA_XML_PATH)
        if not _looks_like_genia_xml(GENIA_XML_PATH):
            raise OSError("extracted file does not look like the GENIA XML corpus")
        return GENIA_XML_PATH
    except (tarfile.TarError, KeyError, OSError) as exc:
        console.print(
            f"[bold red]Could not extract GENIA corpus from "
            f"{tar_path}: {exc}[/bold red]"
        )
        return None
    finally:
        tmp_path.unlink(missing_ok=True)


def _resolve_genia_corpus() -> Path | None:
    """Return the extracted GENIA XML, extracting a local tarball if needed."""
    if GENIA_XML_PATH.is_file() and _looks_like_genia_xml(GENIA_XML_PATH):
        return GENIA_XML_PATH

    for tar_path in (BENCH_DIR / GENIA_TAR_NAME, PROJECT_ROOT / GENIA_TAR_NAME):
        if tar_path.is_file():
            console.print(f"[italic]Extracting GENIA corpus from {tar_path}...[/italic]")
            extracted = _extract_genia_tar(tar_path)
            if extracted is not None:
                return extracted

    return None


def _print_genia_setup_hint() -> None:
    """Explain how to obtain the optional GENIA corpus."""
    console.print(
        "[yellow]GENIA Corpus Evaluation skipped: "
        f"{GENIA_XML_PATH} not found.[/yellow]"
    )
    console.print("To enable it, download and extract the corpus:")
    console.print(f"  curl -L -o {GENIA_TAR_NAME} {GENIA_URL}")
    console.print(
        "  tar -xzf GENIAcorpus3.02.tgz "
        "GENIA_term_3.02/GENIAcorpus3.02.xml"
    )
    console.print(
        "  mv GENIA_term_3.02/GENIAcorpus3.02.xml benchmarks/genia_abstract.xml"
    )
    console.print(
        "Or keep GENIAcorpus3.02.tgz in the project root or benchmarks/ and rerun."
    )


def _load_genia_corpus(path: str):
    """Load GENIA abstract sentences from XML file.

    Yields (pmid, list_of_gold_sentences) per article.
    """
    import xml.etree.ElementTree as ET

    context = ET.iterparse(path, events=("end",))
    for _, elem in context:
        if elem.tag != "article":
            continue
        pmid = elem.findtext("./articleinfo/bibliomisc", default="").strip()
        abstract = elem.find("./abstract")
        if abstract is None:
            elem.clear()
            continue

        sentences = []
        for sent in abstract.findall("sentence"):
            text = " ".join("".join(sent.itertext()).split())
            if text:
                sentences.append(text)

        if sentences:
            yield pmid, sentences

        elem.clear()


def run_golden_tests():
    """Validate SBD libraries against golden test cases.

    For each segmenter, runs all golden test cases and reports:
    - Pass/fail count per library
    - First failure example per library
    - Summary table sorted by accuracy

    Golden tests are the authoritative source of truth for expected behavior.
    """
    segmenters = all_segmenters(lang="en")

    # ---- Golden English benchmark ----
    report = []
    for name, seg in sorted(segmenters.items()):
        result = _evaluate_library(name, seg, GOLDEN_EN_RULES_TEST_CASES)
        report.append(result)
        _print_result_line(name, result, show_failures=True)

    console.print("\n", _build_summary_table(report, "Golden Test Results", "bold cyan"))

    # ---- GENIA Corpus Evaluation (separate table, all segmenters) ----
    console.print("\n[bold]GENIA Corpus Evaluation[/bold]")
    genia_path = _resolve_genia_corpus()
    if genia_path is None:
        _print_genia_setup_hint()
    else:
        try:
            genia_articles = list(_load_genia_corpus(str(genia_path)))
            if not genia_articles:
                console.print(
                    "[yellow]GENIA Corpus Evaluation skipped: no articles found in "
                    f"{genia_path}.[/yellow]"
                )
                return
            genia_cases = [
                (" ".join(gold_sentences), gold_sentences)
                for _, gold_sentences in genia_articles
            ]

            genia_report = []
            for name, seg in sorted(segmenters.items()):
                result = _evaluate_library(name, seg, genia_cases)
                genia_report.append(result)
                _print_result_line(name, result)

            console.print(
                _build_summary_table(genia_report, "GENIA Corpus Evaluation", "magenta")
            )
        except Exception as e:
            console.print(f"[bold red]GENIA evaluation error: {e}[/bold red]")


if __name__ == "__main__":
    run_golden_tests()