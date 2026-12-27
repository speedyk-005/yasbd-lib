"""Build the yasbd-lib paper PDF from Markdown pages."""

import argparse
import re
from pathlib import Path

import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "paper" / "pages"
ASSETS_DIR = ROOT / "assets"
DEFAULT_OUTPUT = ROOT / "paper" / "yasbd-lib-paper.pdf"

PAGE_ORDER = [
    "title_page",
    "abstract",
    "introduction",
    "related_work",
    "method",
    "experiments",
    "results_analysis",
    "discussion",
    "conclusion",
    "references",
]

INLINE_MATH_REPLACEMENTS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\$\(i,\s*j\)\$"), "(<em>i</em>, <em>j</em>)"),
    (re.compile(r"\$S\$"), "<em>S</em>"),
    (re.compile(r"\$n\$"), "<em>n</em>"),
]

# Convert single-asterisk emphasis *text* reliably when not part of **bold**
SINGLE_EM_RE = re.compile(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)")

IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
PLACEHOLDER_RE = re.compile(r"\[Image:\s*([^\]]+)\]")
MD_LINK_RE = re.compile(r'href="(?:\./)?([a-z0-9_-]+)\.md(?:#[^"]*)?"')

CSS = """
@font-face {
  font-family: "PaperCJK";
  src: url("assets/fonts/NotoSansJP[wght].ttf") format("truetype");
}

@page {
  size: A4;
  margin: 1in 0.9in;
}

@page:first {
  margin: 0.65in 0.85in;
}

* {
  box-sizing: border-box;
}

body {
  font-family: "DejaVu Serif", "Noto Serif CJK JP", "Noto Sans CJK JP", Georgia, "Times New Roman", serif;
  font-size: 12pt;
  line-height: 1.5;
  color: #111;
  margin: 0;
}

section.page {
  break-after: page;
}

section.page:last-child {
  break-after: auto;
}

h1, h2, h3, h4 {
  font-family: "DejaVu Sans", "Noto Sans CJK JP", Arial, Helvetica, sans-serif;
  line-height: 1.25;
  color: #111;
}

h1 {
  font-size: 20pt;
  margin: 0 0 0.8em;
}

h2 {
  font-size: 14pt;
  margin: 1.2em 0 0.5em;
  border-bottom: 1px solid #ccc;
  padding-bottom: 0.15em;
}

h3 {
  font-size: 11.5pt;
  margin: 1em 0 0.4em;
}

p {
  margin: 0 0 0.7em;
  text-align: justify;
}

ul, ol {
  margin: 0.4em 0 0.8em 1.2em;
  padding: 0;
}

li {
  margin-bottom: 0.25em;
}

a {
  color: #174a7e;
  text-decoration: none;
}

code {
  font-family: "DejaVu Sans Mono", "Noto Sans Mono CJK JP", Consolas, monospace;
  font-size: 0.9em;
  background: #f3f3f3;
  padding: 0.05em 0.25em;
  border-radius: 2px;
}

pre {
  background: #f6f6f6;
  border: 1px solid #ddd;
  padding: 0.6em;
  overflow: hidden;
  white-space: pre-wrap;
  break-inside: avoid;
}

pre code {
  background: transparent;
  padding: 0;
}

blockquote {
  margin: 0.9em 0;
  padding: 0.5em 0.9em;
  border-left: 3px solid #777;
  background: #f8f8f8;
  color: #222;
}

table {
  border-collapse: collapse;
  width: 100%;
  margin: 0.8em 0 1.2em;
  font-size: 9pt;
}

thead {
  display: table-header-group;
}

tr {
  break-inside: avoid;
}

th, td {
  border: 1px solid #999;
  padding: 0.3em 0.45em;
  text-align: left;
  vertical-align: top;
}

th {
  background: #ececec;
  font-weight: 600;
}

tr:nth-child(even) td {
  background: #fafafa;
}

img {
  max-width: 100%;
  height: auto;
}

p img {
  display: block;
  margin: 0.8em auto;
}

.page-experiments img { width: 88%; }
.page-introduction img { width: 78%; }
.page-method img { width: 82%; }
.page-method img[data-asset="flowchart_two_pass_architecture.png"] {
  width: 100%;
  max-width: none;
  margin: 0.6em auto 1.1em;
}

hr {
  border: 0;
  border-top: 1px solid #ccc;
  margin: 1em 0;
}

/* Title page */

.page-title_page {
  text-align: center;
  font-size: 12pt;
  break-inside: avoid;
}

.page-title_page img {
  width: 3.2in;
  display: block;
  margin: 0.12in auto 0.22in;
}

.page-title_page h1 {
  font-size: 21pt;
  margin: 0.18in 0 0.28in;
}

.page-title_page h3 {
  margin: 0.42in 0 0.25in;
}

.page-title_page p {
  text-align: center;
  margin-bottom: 0.55em;
}

.page-title_page blockquote {
  margin: 0.55em 0.3in;
  padding: 0.45em 0.8em;
}

.page-title_page ul {
  display: inline-block;
  text-align: left;
  margin: 0.22in 0 0;
}

.page-title_page hr {
  margin: 0.55em 0;
}

/* Figure placeholders */

.figure-placeholder {
  border: 1px dashed #999;
  background: #f7f7f7;
  color: #555;
  font-family: "DejaVu Sans", Arial, sans-serif;
  font-size: 9pt;
  padding: 1.2em;
  margin: 0.8em 0;
  text-align: center;
  break-inside: avoid;
}
"""


def resolve_image(src: str) -> str:
    """Resolve image paths from paper/pages or assets/."""
    if src.startswith(("http://", "https://", "data:")):
        return src
    candidate = PAGES_DIR / src
    if candidate.is_file():
        return candidate.as_uri()
    candidate = ASSETS_DIR / src
    if candidate.is_file():
        return candidate.as_uri()
    return src


def normalize_inline_math(text: str) -> str:
    """Convert simple inline LaTeX spans used in the draft to HTML."""
    for pattern, replacement in INLINE_MATH_REPLACEMENTS:
        text = pattern.sub(replacement, text)
    return text


def normalize_single_asterisks(text: str) -> str:
    """Ensure single-asterisk emphasis renders even next to punctuation or code."""
    lines = text.splitlines()
    in_code_block = False
    out: list[str] = []
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            in_code_block = not in_code_block
            out.append(line)
            continue
        if in_code_block:
            out.append(line)
            continue
        parts = re.split(r"(`+[^`]*`+)", line)
        for i, part in enumerate(parts):
            if not part.startswith("`"):
                part = SINGLE_EM_RE.sub(r"<em>\1</em>", part)
            parts[i] = part
        out.append("".join(parts))
    return "\n".join(out)


def preprocess_markdown(text: str, page_name: str) -> str:
    """Normalize page-specific Markdown artifacts before conversion."""
    if page_name == "title_page":
        lines = text.splitlines()
        if lines and lines[0].startswith("# Paper:"):
            lines = lines[1:]
        text = "\n".join(lines).lstrip()

    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = normalize_inline_math(text)
    text = normalize_single_asterisks(text)
    text = IMAGE_RE.sub(
        lambda m: f"![{m.group(1)}]({resolve_image(m.group(2).strip())})",
        text,
    )
    return PLACEHOLDER_RE.sub(
        lambda m: f'<div class="figure-placeholder">[Image: {m.group(1)}]</div>',
        text,
    )


def tag_resolved_images(html_body: str) -> str:
    """Attach a normalized asset filename attribute for per-image CSS sizing."""

    def _add_attr(match: re.Match[str]) -> str:
        attrs = match.group(1)
        src_match = re.search(r'src="([^"]+)"', attrs)
        if not src_match:
            return match.group(0)
        asset_name = Path(src_match.group(1).split("?", 1)[0]).name
        return f'<img{attrs} data-asset="{asset_name}">'

    return re.sub(r"<img([^>]*)>", _add_attr, html_body)


def rewrite_section_links(html_body: str, page_names: set[str]) -> str:
    """Rewrite relative .md section links to internal PDF anchor IDs."""

    def _replace(match: re.Match[str]) -> str:
        target = match.group(1)
        if target in page_names:
            return f'href="#page-{target}"'
        return match.group(0)

    return MD_LINK_RE.sub(_replace, html_body)


def render_page(page_name: str, included_pages: set[str]) -> str:
    path = PAGES_DIR / f"{page_name}.md"
    if not path.is_file():
        raise FileNotFoundError(path)
    md_text = preprocess_markdown(path.read_text(encoding="utf-8"), page_name)
    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists", "smarty"],
    )
    html_body = tag_resolved_images(html_body)
    html_body = rewrite_section_links(html_body, included_pages)
    return (
        f'<section class="page page-{page_name}" id="page-{page_name}">{html_body}</section>'
    )


def build_pdf(page_names: list[str], output: Path) -> None:
    included_pages = set(page_names)
    sections = "\n".join(render_page(name, included_pages) for name in page_names)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>yasbd-lib Paper</title>
<style>{CSS}</style>
</head>
<body>{sections}</body>
</html>"""
    output.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=html, base_url=str(ROOT)).write_pdf(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pages",
        nargs="+",
        default=PAGE_ORDER,
        choices=PAGE_ORDER,
        help="Pages to include in the PDF (default: all pages).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output PDF path (default: {DEFAULT_OUTPUT.relative_to(ROOT)}).",
    )
    args = parser.parse_args()
    build_pdf(args.pages, args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
