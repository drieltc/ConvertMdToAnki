#!/usr/bin/env python3
"""Convert a Markdown file of questions into an Anki-compatible TXT file.

Rules:
- Questions are lines that start with one or more '#' followed by a space.
- Answers are everything until the next question.
- If an answer contains lines starting with '- ' it's converted to an unordered HTML list.
- If an answer contains lines starting with '1. ' or any numbered list it's converted to an ordered HTML list.
- Otherwise line breaks in answers become '<br>'.
- A header (CABECALHO) is written before each flashcard.
"""
import argparse
import re
from pathlib import Path
from typing import List, Tuple


DEFAULT_HEADER_LINES = "#html:true"


def decode_separator(sep_str: str) -> str:
    """Decode shell-style escape sequences (e.g. '\\t') into actual characters."""
    # Interpret common names
    names = {
        "tab": "\t",
        "pipe": "|",
        "comma": ",",
        "semicolon": ";",
        "space": " ",
    }
    if sep_str in names:
        return names[sep_str]
    # decode backslash escapes
    try:
        return sep_str.encode("utf-8").decode("unicode_escape")
    except Exception:
        return sep_str


def lines_are_ordered(items: List[str]) -> bool:
    return any(re.match(r"^\s*\d+\.\s+", ln) for ln in items)


def lines_are_unordered(items: List[str]) -> bool:
    return any(ln.lstrip().startswith("- ") for ln in items)


def to_html_list(items: List[str], ordered: bool = False) -> str:
    """Render a compact HTML list without newlines between <li> elements."""
    tag = "ol" if ordered else "ul"
    li_parts: List[str] = []
    if ordered:
        for ln in items:
            m = re.match(r"^\s*\d+\.\s*(.*)$", ln)
            text = m.group(1).strip() if m else ln.strip()
            li_parts.append(f"<li>{text}</li>")
    else:
        for ln in items:
            text = ln.lstrip()[2:].strip() if ln.lstrip().startswith("- ") else ln.strip()
            li_parts.append(f"<li>{text}</li>")
    inner = "".join(li_parts)
    return f"<{tag}>{inner}</{tag}>"


def process_answer(answer_lines: List[str]) -> str:
    """Normalize answer lines into either an HTML list or string with <br> breaks."""
    # Trim leading/trailing blank lines
    while answer_lines and answer_lines[0].strip() == "":
        answer_lines.pop(0)
    while answer_lines and answer_lines[-1].strip() == "":
        answer_lines.pop()

    if not answer_lines:
        return ""

    if lines_are_ordered(answer_lines):
        return to_html_list(answer_lines, ordered=True)
    if lines_are_unordered(answer_lines):
        return to_html_list(answer_lines, ordered=False)

    # No list detected — preserve line breaks as <br>
    joined = "\n".join(line.rstrip() for line in answer_lines)
    joined = re.sub(r"\n{2,}", "<br><br>", joined)
    return joined.replace("\n", "<br>")


def parse_markdown(path: Path) -> List[Tuple[str, str]]:
    """Parse headings and answers from a markdown file into (title, answer) pairs."""
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    with path.open(encoding="utf-8") as f:
        raw = f.read().splitlines()

    cards: List[Tuple[str, str]] = []
    current_title = None
    current_answer: List[str] = []

    for ln in raw:
        if re.match(r"^\s*#+\s+", ln):
            if current_title is not None:
                cards.append((current_title, process_answer(current_answer)))
            current_title = re.sub(r"^\s*#+\s+", "", ln).strip()
            current_answer = []
        else:
            if current_title is not None:
                current_answer.append(ln)
            else:
                # ignore text before first heading
                continue

    if current_title is not None:
        cards.append((current_title, process_answer(current_answer)))

    return cards


def write_output(cards: List[Tuple[str, str]], out_path: Path, separator: str, header: str | None) -> None:
    sep_display = separator
    with out_path.open("w", encoding="utf-8") as f:
        for title, answer in cards:
            f.write(header + "\n" + title + sep_display + answer + "\n\n")


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Convert Markdown Q/A to Anki TXT flashcards")
    p.add_argument("-i", "--input", default="NovasQuestoes.md", help="Input markdown file")
    p.add_argument("-o", "--output", default="NovasQuestoes.txt", help="Output txt file")
    p.add_argument("-s", "--separator", default="|", help="Field separator (e.g. '\\t', 'tab', '|', 'pipe')")
    p.add_argument("--no-header", dest="no_header", action="store_true", help="Do not write header lines")
    p.add_argument("--header", dest="header", help="Custom header string (overrides auto header). Use literal '\\n' for newlines.")
    return p


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    sep = decode_separator(args.separator)

    header = DEFAULT_HEADER_LINES

    print(f"Reading {input_path}")
    cards = parse_markdown(input_path)
    print(f"Found {len(cards)} cards")
    write_output(cards, output_path, sep, header)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
