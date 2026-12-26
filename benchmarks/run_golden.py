from bench_utils import all_segmenters
from EN_GOLDEN_DATA import GOLDEN_EN_RULES_TEST_CASES
from rich import box
from rich.console import Console
from rich.table import Table
from scorer import evaluate_segmentation

console = Console()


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
    table.add_column("Score", justify="right", style="bold")
    table.add_column("Precision", justify="right")
    table.add_column("Recall", justify="right")
    table.add_column("F1", justify="right", style="bold")
    table.add_column("TP", justify="right")
    table.add_column("FP", justify="right")
    table.add_column("FN", justify="right")

    for r in sorted(report, key=lambda x: -x["pct"]):
        color = _score_color(r["pct"])
        table.add_row(
            r["name"],
            f"{r['passed']:2d}/{r['total']}",
            f"[{color}]{r['pct']:5.1f}%[/{color}]",
            f"{r['precision']:5.1%}",
            f"{r['recall']:5.1%}",
            f"{r['f1']:5.1%}",
            str(r["tp"]),
            str(r["fp"]),
            str(r["fn"]),
        )
    return table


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
    genia_path = "benchmarks/genia_abstract.xml"
    try:
        genia_articles = list(_load_genia_corpus(genia_path))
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
    except FileNotFoundError:
        console.print(f"[italic]GENIA corpus not found: [/italic][bold]{genia_path}[/bold]")
    except Exception as e:
        console.print(f"[bold red]GENIA evaluation error: {e}[/bold red]")


if __name__ == "__main__":
    run_golden_tests()