#!/usr/bin/env python3
"""변환 결과를 Hugo 콘텐츠로 조립한다: front matter + 본문 + 이미지 배치."""
import argparse, datetime as dt, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from convert import convert_one

CONTENT_MARK = '<div class="contents_style">'
# 코드 블록으로 감싸야 하는 셸 명령이 평문으로 들어 있는 글 — 자동화하지 않고 표시만 한다.
NEEDS_CODE_REVIEW = {37, 238, 239, 254, 256, 258, 259, 260, 264, 268, 269, 272, 276, 277, 278}


def yaml_str(v: str) -> str:
    return '"' + v.replace('\\', '\\\\').replace('"', '\\"') + '"'


def main() -> int:
    ap = argparse.ArgumentParser()
    for f in ("manifest", "keep", "tagmap", "backup", "contentdir", "imagedir", "report"):
        ap.add_argument("--" + f, required=True)
    a = ap.parse_args()

    posts = {p["id"]: p for p in json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))}
    keep = json.loads(pathlib.Path(a.keep).read_text(encoding="utf-8"))
    tagmap = json.loads(pathlib.Path(a.tagmap).read_text(encoding="utf-8"))
    root = pathlib.Path(a.backup)
    cdir = pathlib.Path(a.contentdir); cdir.mkdir(parents=True, exist_ok=True)
    idir = pathlib.Path(a.imagedir)

    # /entry/<슬러그> 는 제목에서 나오므로 제목이 같은 글끼리 충돌한다 (/46≡/169, /49≡/171).
    # Hugo 는 경고만 내고 조용히 덮어쓴다. 한 URL 은 한 글만 가질 수 있으므로
    # 가장 오래된(=번호가 작은) 글에 주고 나머지는 번호 별칭만 남긴다.
    entry_owner = {}
    for pid in sorted(keep):
        entry_owner.setdefault(posts[pid]["entry_slug"], pid)

    reports, seen_slug = [], {}
    for pid in keep:
        p = posts[pid]
        f = root / p["html"]
        body = f.read_text(encoding="utf-8", errors="replace").split(CONTENT_MARK, 1)[-1]
        md, rep = convert_one(pid, body, f.parent / "img", idir)

        slug = p["slug"] or str(pid)
        if slug in seen_slug:                      # 같은 슬러그 = 같은 대상 경로. Hugo 는 조용히 덮어쓴다.
            slug = f"{slug}-{pid}"
            rep["warn"].append(f"슬러그 충돌로 -{pid} 를 붙임")
        seen_slug[slug] = pid

        date = p["date"].replace(" ", "T") + "+09:00" if p["date"] else "1970-01-01T00:00:00+09:00"
        allow = set(tagmap.get("allow", []))
        cand = set(tagmap.get("category", {}).get(p["category"], []))
        for t in p["tags"]:
            cand.add(tagmap.get("tag", {}).get(t.strip(), t.strip()))
        # 허용 목록 밖은 버린다. 티스토리 태그 74개를 그대로 들이면 태그 페이지가
        # 22개에서 160개로 늘고, disablePathToLower 탓에 AGCM/AGCMs 가 갈라진다.
        dropped = sorted(t for t in cand if t and t not in allow)
        if dropped:
            rep["warn"].append(f"허용 목록 밖 태그 버림: {dropped}")
        tags = sorted(t for t in cand if t in allow)

        aliases = [yaml_str(f"/{pid}/")]
        if entry_owner.get(p["entry_slug"]) == pid:
            aliases.append(yaml_str("/entry/" + p["entry_slug"] + "/"))
        else:
            rep["warn"].append(
                f"/entry/ 별칭은 {entry_owner[p['entry_slug']]} 번 글이 가져감 (제목 중복)")

        fm = ["---",
              f"title: {yaml_str(p['title'])}",
              "author: 김동훈",
              f"date: {date}",
              f"tags: [{', '.join(tags)}]" if tags else "tags: []",
              f"slug: {yaml_str(slug)}",
              f"aliases: [{', '.join(aliases)}]",
              "draft: true",
              f"tistory_id: {pid}"]
        if pid in NEEDS_CODE_REVIEW:
            fm.append('needs_review: "codeblocks"   # 셸 명령이 평문이라 코드 블록으로 감싸야 함')
        fm.append("---")

        (cdir / f"{pid}-{slug}.md").write_text("\n".join(fm) + "\n\n" + md, encoding="utf-8")
        rep["slug"] = slug
        reports.append(rep)

    pathlib.Path(a.report).write_text(
        json.dumps(reports, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [r for r in reports if r["ratio"] < 0.97]
    print(f"{len(reports)}편 작성 -> {cdir}")
    print(f"본문 유실 의심(ratio<0.97): {len(bad)}편  {[r['id'] for r in bad][:20]}")
    print(f"경고가 있는 글: {sum(1 for r in reports if r['warn'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
