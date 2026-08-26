#!/usr/bin/env python3
"""초안 검토용 색인 페이지를 만든다.

180편을 목록 페이지로 하나씩 넘겨 보는 것은 느리다. 원본 카테고리별로 묶은 표를
한 장으로 만들어, 제목을 눌러 확인하고 번호만 적어 두면 되게 한다.
이 페이지 자체도 draft 라서 공개 사이트에는 나가지 않는다.
"""
import argparse, collections, glob, json, pathlib, re

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    man = {p["id"]: p for p in json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))}
    rep = {r["id"]: r for r in json.loads(pathlib.Path(a.report).read_text(encoding="utf-8"))}

    rows = []
    for f in glob.glob("content/posts/tistory/*.md"):
        src = pathlib.Path(f).read_text(encoding="utf-8")
        pid = int(re.search(r"^tistory_id: (\d+)$", src, re.M).group(1))
        slug = re.search(r'^slug: "(.*?)"$', src, re.M).group(1)
        d = re.search(r"^date: (\d{4})-(\d{2})-(\d{2})", src, re.M)
        body = src.split("---", 2)[2]
        rows.append(dict(
            id=pid, title=man[pid]["title"], cat=man[pid]["category"] or "(분류 없음)",
            url=f"/{d.group(1)}/{d.group(2)}/{slug}/", date=f"{d.group(1)}-{d.group(2)}-{d.group(3)}",
            chars=man[pid]["text_len"], imgs=len(man[pid]["local_images"]),
            yt=len(man[pid]["youtube"]), code=body.count("```") // 2,
            dead=sum(1 for w in rep.get(pid, {}).get("warn", []) if "죽은 링크" in w),
            lost=sum(1 for w in rep.get(pid, {}).get("warn", []) if "이미지 소실" in w),
            tags=re.search(r"^tags: \[(.*)\]$", src, re.M).group(1),
        ))

    by_cat = collections.defaultdict(list)
    for r in rows:
        by_cat[r["cat"]].append(r)

    out = ["---", 'title: "초안 검토 목록"', 'description: "티스토리에서 옮겨 온 초안 180편"',
           "draft: true", "showTableOfContents: true", "showDate: false", "showAuthor: false",
           "showReadingTime: false", "showPagination: false", "showTaxonomies: false", "---", "",
           f"티스토리에서 옮겨 온 **{len(rows)}편**입니다. 전부 초안이라 공개 사이트에는 나가지 않습니다.",
           "", "제목을 눌러 확인하시고, **공개할 글의 번호**만 적어 주시면 제가 한꺼번에 공개로 바꾸겠습니다.",
           "", "표의 뜻 — **번호**는 티스토리 글 번호 · **분량**은 본문 글자수 ·",
           "**그림/영상/코드**는 각각 개수 · **소실**은 되살릴 수 없는 이미지 수 ·",
           "**죽은링크**는 응답 없는 주소 수(링크는 풀고 주소만 남겨 둠).", ""]

    for cat in sorted(by_cat, key=lambda c: (-len(by_cat[c]), c)):
        items = sorted(by_cat[cat], key=lambda r: r["date"])
        out += [f"## {cat} ({len(items)}편)", "",
                "| 번호 | 날짜 | 제목 | 분량 | 그림 | 영상 | 코드 | 소실 | 죽은링크 |",
                "|---:|---|---|---:|---:|---:|---:|---:|---:|"]
        for r in items:
            def z(n):
                return str(n) if n else ""
            out.append(f"| {r['id']} | {r['date']} | [{r['title']}]({r['url']}) | "
                       f"{r['chars']:,} | {z(r['imgs'])} | {z(r['yt'])} | {z(r['code'])} | "
                       f"{z(r['lost'])} | {z(r['dead'])} |")
        out.append("")

    pathlib.Path(a.out).write_text("\n".join(out), encoding="utf-8")
    print(f"{len(rows)}편 / {len(by_cat)}개 분류 -> {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
