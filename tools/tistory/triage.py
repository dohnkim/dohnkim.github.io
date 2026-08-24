#!/usr/bin/env python3
"""manifest.json 에 선별 규칙을 적용해 keep.json / skip.json 을 만든다.

규칙은 전부 집합 연산으로 처리하고 결과 수를 출력한다. 브리핑의 산술을 믿지 않는다.
"""
import argparse, collections, json, pathlib

# 순환 안내문: 본문이 "자세한 내용은 블로그를 보세요" + 링크뿐이고,
# 가리키는 대상이 이미 이 저장소에 있다.
CIRCULAR = {281, 282, 283, 284}
# 공지는 글이 아니다. /70 /71 은 소개 페이지 재료로만 쓴다.
NOTICES_NOT_POSTS = {70, 71}
EMPTY_LIMIT = 60


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()

    posts = json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))
    by_id = {p["id"]: p for p in posts}

    # --- 중복: 제목+본문+영상+링크 지문이 같을 때만. 본문 텍스트만 보면
    #     /4 /5 /7 처럼 문구가 같고 YouTube 영상이 다른 글을 잘못 묶는다.
    groups = collections.defaultdict(list)
    for p in posts:
        if p["text_len"] > 0:
            groups[p["fingerprint"]].append(p["id"])
    dup_groups = [sorted(v) for v in groups.values() if len(v) > 1]
    dup_drop = {i for g in dup_groups for i in g[1:]}

    # --- 제목만 같은 것들: 자동 삭제하지 않고 검토 목록으로만 넘긴다.
    by_title = collections.defaultdict(list)
    for p in posts:
        by_title[p["title"].strip()].append(p["id"])
    suspect_dups = [sorted(v) for v in by_title.values()
                    if len(v) > 1 and not set(v) & dup_drop]

    skip, reasons = {}, {}

    def mark(pid, why):
        if pid not in skip:
            skip[pid] = why

    for p in posts:
        pid = p["id"]
        if pid in NOTICES_NOT_POSTS:
            mark(pid, "공지 — 소개 페이지 재료로 사용")
        elif p["category"].endswith("Monograph"):
            mark(pid, "Monograph — 논문 초록 + 죽은 PDF 링크뿐")
        elif pid in CIRCULAR:
            mark(pid, "순환 안내문 — 대상 글이 이미 저장소에 있음")
        elif pid in dup_drop:
            mark(pid, "완전 중복")
        elif (p["text_len"] < EMPTY_LIMIT
              and not p["youtube"] and not p["local_images"]):
            # 영상이나 이미지가 있으면 본문이 짧아도 남긴다.
            # /2 /4 /5 /6 /7 /8 은 본문 한 줄이지만 유일하게 남은 쓰나미 영상을 담고 있다.
            mark(pid, "빈 글 — 본문 60자 미만, 이미지·영상 없음")

    keep = [p["id"] for p in posts if p["id"] not in skip]

    out = pathlib.Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "keep.json").write_text(json.dumps(sorted(keep), indent=1), encoding="utf-8")
    (out / "skip.json").write_text(
        json.dumps({str(k): v for k, v in sorted(skip.items())},
                   ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "review.json").write_text(json.dumps({
        "제목이 같아 확인 필요": suspect_dups,
        "자동 제외한 완전 중복": dup_groups,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"전체 {len(posts)}  →  가져옴 {len(keep)}  /  제외 {len(skip)}")
    for why, n in collections.Counter(skip.values()).most_common():
        print(f"  {n:4d}  {why}")
    print("\n영상·이미지 때문에 살린 짧은 글:",
          sorted(i for i in keep if by_id[i]["text_len"] < EMPTY_LIMIT))
    print("제목만 같아 검토가 필요한 묶음:", suspect_dups)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
