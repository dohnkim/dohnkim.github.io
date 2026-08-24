#!/usr/bin/env python3
"""지정한 줄 범위를 코드 펜스로 감싼다.

범위는 사람이 글을 읽고 정한다. 자동 판정은 하지 않는다 — 산문과 명령이 섞인 줄에서
반드시 틀리고, 틀린 결과가 멀쩡한 코드 블록처럼 보여서 아무도 눈치채지 못한다.

펜스 안에서는 마크다운 변환 과정에 생긴 흔적을 되돌린다:
  \\#  -> #      (줄머리 # 이 제목이 되는 것을 막으려고 붙인 것)
  `x`  -> x      (<inode 번호> 처럼 태그로 오인될 뻔해 백틱으로 감싼 것)
  \\*  -> *,  \\_ -> _,  \\<  -> <
그리고 줄 끝의 하드 브레이크용 공백 두 칸을 없앤다.
"""
import argparse, json, pathlib, re

ARTIFACT = [
    # 코드 안에서 굵게 표시는 의미가 없고 복붙만 망친다. \** 는 원본의
    # `\<STRONG>${HYCOMHOME}</STRONG>` 가 남긴 흔적이다.
    (re.compile(r"\\?\*\*"), ""),
    (re.compile(r"\\([#*_`<>\[\]])"), r"\1"),
    (re.compile(r"`(<[^`>]*>)`"), r"\1"),
    (re.compile(r"[ \t]+$"), ""),
]


def clean(line: str) -> str:
    for pat, rep in ARTIFACT:
        line = pat.sub(rep, line)
    return line


def apply(path: pathlib.Path, spans: list, dry: bool) -> int:
    lines = path.read_text(encoding="utf-8").split("\n")
    # 뒤에서부터 넣어야 앞쪽 줄번호가 밀리지 않는다
    for span in sorted(spans, key=lambda s: -s[0]):
        start, end = span[0] - 1, span[1]          # 1-기준 -> 0-기준, end 포함
        lang = span[2] if len(span) > 2 else "bash"
        indent = span[3] if len(span) > 3 else 0
        drop_ordinal = len(span) > 4 and span[4]
        block = [clean(l) for l in lines[start:end]]
        if drop_ordinal:
            # 목록 항목 자체가 명령인 경우. 코드 블록 안의 "1. % wget" 은 오타처럼 보인다.
            block = [re.sub(r"^\s*\d+\.\s+", "", l) for l in block]
        # 지정한 들여쓰기만큼만 남기고 공통 들여쓰기는 벗긴다
        common = min((len(l) - len(l.lstrip()) for l in block if l.strip()), default=0)
        block = [(l[common:] if l.strip() else "") for l in block]
        pad = " " * indent
        fenced = [pad + "```" + lang] + [(pad + l if l else "") for l in block] + [pad + "```"]
        lines[start:end] = fenced
    out = "\n".join(lines)
    if dry:
        print(out)
    else:
        path.write_text(out, encoding="utf-8")
    return len(spans)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True, help='{"파일명": [[시작줄, 끝줄, "언어", 들여쓰기], ...]}')
    ap.add_argument("--dir", default="content/posts/tistory")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    spec = json.loads(pathlib.Path(a.spec).read_text(encoding="utf-8"))
    n = 0
    for name, spans in spec.items():
        matches = list(pathlib.Path(a.dir).glob(name))
        if len(matches) != 1:
            raise SystemExit(f"파일을 특정하지 못함: {name} -> {matches}")
        n += apply(matches[0], spans, a.dry)
        print(f"  {matches[0].name}: {len(spans)}개 블록")
    print(f"총 {n}개 코드 블록")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
