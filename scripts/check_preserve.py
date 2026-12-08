#!/usr/bin/env python3
"""Compare protected Markdown tokens, using only the Python standard library."""
import argparse
import difflib
import json
from pathlib import Path
import re
import sys


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})([^\r\n]*)")
INLINE = re.compile(r"(?<!`)(`+)(?!`)(.*?)(?<!`)\1(?!`)", re.DOTALL)
URL = re.compile(r"(?:https?|ftp)://[^\s<>`\"\u3000]+")
# Paths are deliberately lexical: a slash, filename extension, or dotfile.
PART = r"[\w.@+~%-]+"
PATH = re.compile(
    rf"(?<![\w/\\])(?:[A-Za-z]:\\(?:{PART}\\)*{PART}"
    rf"|(?:~/|\./|\.\./|/)?(?:{PART}/)+{PART}/?"
    rf"|/{PART}/?|\.{PART}|{PART}\.[A-Za-z][A-Za-z0-9_-]*)"
    r"(?![\w/\\])"
)
NUMBER = re.compile(
    r"[vV]?\d+(?:\.\d+){2,}(?:-[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*)?(?:\+[A-Za-z0-9.-]+)?"
    r"|\d{4}[-/]\d{1,2}[-/]\d{1,2}"
    r"|[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?"
)


def mask(text, start, end):
    """Retain offsets and line breaks while hiding an already protected span."""
    return text[:start] + re.sub(r"[^\r\n]", " ", text[start:end]) + text[end:]


def code_spans(text):
    """Recognize fenced blocks and top-level four-space/tab indented blocks."""
    lines = text.splitlines(keepends=True)
    spans = []
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))
    i = 0
    while i < len(lines):
        opening = FENCE.match(lines[i])
        if opening:
            start = i
            marker = opening.group(1)
            closing = re.compile(r"^ {0,3}" + re.escape(marker[0])
                                 + "{" + str(len(marker)) + r",}[ \t]*(?:\r?\n)?$")
            i += 1
            while i < len(lines) and not closing.fullmatch(lines[i]):
                i += 1
            if i < len(lines):
                i += 1
            spans.append((offsets[start], offsets[i]))
        elif lines[i].startswith(("    ", "\t")) and lines[i].strip():
            start = i
            i += 1
            while i < len(lines) and (lines[i].startswith(("    ", "\t")) or not lines[i].strip()):
                i += 1
            spans.append((offsets[start], offsets[i]))
        else:
            i += 1
    return spans


def extract(text):
    result = {name: [] for name in ("코드 블록", "인라인 코드", "URL", "파일 경로", "숫자·버전·날짜")}
    rest = text
    for start, end in code_spans(text):
        result["코드 블록"].append(text[start:end])
        rest = mask(rest, start, end)
    for match in list(INLINE.finditer(rest)):
        result["인라인 코드"].append(match.group())
        rest = mask(rest, match.start(), match.end())
    for match in list(URL.finditer(rest)):
        value = match.group().rstrip(".,;:!?。")
        # Keep balanced parentheses in URLs; omit Markdown/English wrappers.
        while value.endswith(")") and value.count(")") > value.count("("):
            value = value[:-1]
        while value.endswith("]") and value.count("]") > value.count("["):
            value = value[:-1]
        result["URL"].append(value)
        rest = mask(rest, match.start(), match.start() + len(value))
    for match in list(PATH.finditer(rest)):
        value = match.group().rstrip(".")
        result["파일 경로"].append(value)
        rest = mask(rest, match.start(), match.start() + len(value))
    result["숫자·버전·날짜"] = [m.group() for m in NUMBER.finditer(rest)]
    return result


def compare(original, revised):
    before, after = extract(original), extract(revised)
    differences = []
    for category in before:
        if before[category] != after[category]:
            differences.append((category, before[category], after[category]))
    return differences


def read_exact(path):
    with Path(path).open(encoding="utf-8", newline="") as source:
        return source.read()


def main(argv=None):
    parser = argparse.ArgumentParser(description="한국어 Markdown의 코드·URL·경로·숫자 보존 검사")
    parser.add_argument("original", help="원문 UTF-8 파일")
    parser.add_argument("revised", help="고친 UTF-8 파일")
    args = parser.parse_args(argv)
    try:
        changes = compare(read_exact(args.original), read_exact(args.revised))
    except (OSError, UnicodeError) as error:
        print(f"입력 오류: {error}", file=sys.stderr)
        return 2
    if not changes:
        print("통과: 보호 대상의 내용·개수·종류별 순서가 같습니다.")
        return 0
    for category, before, after in changes:
        print(f"실패: {category}")
        # JSON escaping makes spaces, tabs, and newline changes visible.
        left = [json.dumps(item, ensure_ascii=False) + "\n" for item in before]
        right = [json.dumps(item, ensure_ascii=False) + "\n" for item in after]
        for line in difflib.unified_diff(left, right, fromfile="원문", tofile="수정문"):
            print(line, end="")
    return 1


if __name__ == "__main__":
    sys.exit(main())
