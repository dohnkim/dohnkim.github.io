#!/usr/bin/env python3
"""고른 초안을 공개로 바꾼다: draft 제거 + 요약문 삽입.

요약문은 기존 13편과 같은 자리(title 바로 아래)에 description·summary 로 넣는다.
목록 카드에 그대로 보이는 문장이라, 비워 두면 본문 앞부분이 중간에서 잘려 나온다.
"""
import argparse, glob, json, pathlib, re


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True, help="공개할 티스토리 글 번호 (공백 구분)")
    ap.add_argument("--summaries", required=True)
    ap.add_argument("--dir", default="content/posts/tistory")
    a = ap.parse_args()

    ids = [int(x) for x in pathlib.Path(a.ids).read_text().split()]
    summ = json.loads(pathlib.Path(a.summaries).read_text(encoding="utf-8"))

    files = {}
    for f in glob.glob(f"{a.dir}/*.md"):
        src = pathlib.Path(f).read_text(encoding="utf-8")
        files[int(re.search(r"^tistory_id: (\d+)$", src, re.M).group(1))] = pathlib.Path(f)

    missing = [i for i in ids if i not in files]
    if missing:
        raise SystemExit(f"초안에 없는 번호: {missing}")
    nosum = [i for i in ids if str(i) not in summ]
    if nosum:
        raise SystemExit(f"요약문이 없는 번호: {nosum}")

    n = 0
    for i in ids:
        p = files[i]
        s = p.read_text(encoding="utf-8")
        if "\ndraft: true" not in s:
            print(f"  {i}: 이미 공개 상태 — 건너뜀")
            continue
        s = s.replace("\ndraft: true", "", 1)
        text = summ[str(i)]
        assert '"' not in text
        s = re.sub(r"^(title: .*)$",
                   lambda m: f'{m.group(1)}\ndescription: "{text}"\nsummary: "{text}"',
                   s, count=1, flags=re.M)
        p.write_text(s, encoding="utf-8")
        n += 1
    print(f"공개로 전환: {n}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
