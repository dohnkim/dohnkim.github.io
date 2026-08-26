#!/usr/bin/env python3
"""티스토리 내부 상호참조를 이 저장소의 내부 링크로 바꾼다.

옮겨 온 글끼리 http://www.dhkim.info/238 처럼 서로를 가리킨다. 티스토리를 살려 둘
예정이라 링크가 깨지지는 않지만, 옮긴 글은 옮긴 글끼리 연결되는 편이 맞다.
대상이 반입 대상이 아니면(제외된 글) 원래 링크를 그대로 둔다 — 404 를 만들지 않는다.

**이관 글끼리만 바꾼다.** 기존 공개 글(content/posts/*.md)에서 이관 글을 가리키게 바꾸면
대상이 아직 draft 라서 공개 사이트에서 404 가 된다. 그 글들을 공개하실 때 함께 고치면 된다.
"""
import argparse, glob, json, pathlib, re

PAT = re.compile(r"https?://(?:www\.)?(?:dhkim\.info|dhkim\.tistory\.com)/(\d+)/?")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--keep", required=True)
    ap.add_argument("--dirs", nargs="+", required=True)
    a = ap.parse_args()

    posts = {p["id"]: p for p in json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))}
    keep = set(json.loads(pathlib.Path(a.keep).read_text(encoding="utf-8")))
    # 반입한 글은 /<연>/<월>/<슬러그>/ 로 산다. 슬러그 충돌 보정까지 반영해야 하므로
    # 실제로 쓴 파일의 front matter 에서 읽는다.
    perma = {}
    for f in glob.glob("content/posts/tistory/*.md"):
        src = pathlib.Path(f).read_text(encoding="utf-8")
        pid = int(re.search(r"^tistory_id: (\d+)$", src, re.M).group(1))
        slug = re.search(r'^slug: "(.*?)"$', src, re.M).group(1)
        d = re.search(r"^date: (\d{4})-(\d{2})", src, re.M)
        perma[pid] = f"/{d.group(1)}/{d.group(2)}/{slug}/"

    drafts = {pid for pid, f in ((int(re.search(r"^tistory_id: (\d+)$", pathlib.Path(x).read_text(encoding="utf-8"), re.M).group(1)), x)
                                 for x in glob.glob("content/posts/tistory/*.md"))
              if "draft: true" in pathlib.Path(f).read_text(encoding="utf-8")}

    changed, kept_external = 0, []
    for d in a.dirs:
        for f in sorted(glob.glob(f"{d}/*.md")):
            p = pathlib.Path(f)
            src = p.read_text(encoding="utf-8")

            def sub(m):
                nonlocal changed
                pid = int(m.group(1))
                # 공개 글이 초안을 가리키면 공개 사이트에서 404 가 된다.
                # 대상이 아직 초안이면 원문 주소를 그대로 둔다.
                if pid in keep and pid in perma and pid not in drafts:
                    changed += 1
                    return perma[pid]
                kept_external.append((f.split("/")[-1], pid,
                                      "반입 제외" if pid in posts else "존재하지 않음"))
                return m.group(0)

            new = PAT.sub(sub, src)
            if new != src:
                p.write_text(new, encoding="utf-8")

    print(f"내부 링크로 바꾼 것: {changed}개")
    if kept_external:
        print("외부 링크로 남긴 것:")
        for f, pid, why in kept_external:
            print(f"   {pid:4d}  {why:8s}  {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
