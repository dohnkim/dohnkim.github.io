#!/usr/bin/env python3
"""티스토리 원본 글 상단에 붙일 이전 안내를 만든다.

티스토리 관리자에는 접근할 수 없으므로 붙여넣을 것을 만들어 준다.
옮긴 글은 각각의 새 주소로, 옮기지 않은 글은 블로그 첫 화면으로 보낸다.

주의) 티스토리는 방문자를 다른 사이트로 강제 전환하는 것을 금지한다(공지 2674).
      그래서 자동 이동 스크립트가 아니라 사람이 눌러서 가는 안내만 만든다.
"""
import argparse, glob, html, json, pathlib, re

CARD = """<div style="border:1px solid #d7dde3;border-left:4px solid #06b6d4;border-radius:6px;padding:14px 16px;margin:0 0 24px;background:#f5f8fa;font-size:15px;line-height:1.7;">
  <b>이 글은 새 블로그로 옮겼습니다.</b><br>
  최신 내용은 <a href="{url}" target="_blank" rel="noopener">{label}</a> 에서 보실 수 있습니다.
</div>"""

GENERIC = """<div style="border:1px solid #d7dde3;border-left:4px solid #06b6d4;border-radius:6px;padding:14px 16px;margin:0 0 24px;background:#f5f8fa;font-size:15px;line-height:1.7;">
  <b>이 블로그는 <a href="https://dhkim.info" target="_blank" rel="noopener">dhkim.info</a> 로 옮겼습니다.</b><br>
  이 글은 아직 옮기지 않아 여기 남겨 둡니다. 새 글과 정리된 자료는 새 블로그에 있습니다.
</div>"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    rows = []
    for f in glob.glob("content/posts/tistory/*.md"):
        s = pathlib.Path(f).read_text(encoding="utf-8")
        if "\ndraft: true" in s:
            continue
        pid = int(re.search(r"^tistory_id: (\d+)$", s, re.M).group(1))
        slug = re.search(r'^slug: "(.*?)"$', s, re.M).group(1)
        d = re.search(r"^date: (\d{4})-(\d{2})", s, re.M)
        rows.append(dict(id=pid,
                         title=re.search(r'^title: "(.*?)"$', s, re.M).group(1),
                         url=f"https://dhkim.info/{d.group(1)}/{d.group(2)}/{slug}/"))
    rows.sort(key=lambda r: r["id"])

    out = ["# 티스토리 이전 안내 붙이기", "",
           f"옮긴 글 **{len(rows)}편**은 각자의 새 주소로, 나머지는 블로그 첫 화면으로 보냅니다.", "",
           "## 먼저: 전체에 한 번만 붙이는 방법 (권장)", "",
           "글 하나하나 고치는 것보다 **사이드바에 배너 하나**를 두는 편이 빠릅니다.",
           "티스토리 관리 → **꾸미기 → 사이드바** → HTML 배너 추가 → 아래를 붙여넣기.", "",
           "```html", GENERIC.strip(), "```", "",
           "스킨의 글 템플릿을 고쳐 모든 글 본문 위에 넣을 수도 있지만",
           "(관리 → 꾸미기 → 스킨 편집 → html 편집), 스킨을 바꾸면 사라지므로 사이드바가 안전합니다.", "",
           "## 옮긴 54편: 글마다 정확한 새 주소로", "",
           "원문을 열어 수정 → **HTML 모드**로 바꾸고 본문 맨 위에 붙여넣으시면 됩니다.",
           "링크가 그 글의 새 주소를 정확히 가리킵니다.", "",
           "> 자동 이동(리다이렉트) 스크립트는 넣지 않았습니다. 티스토리가 방문자를 다른",
           "> 사이트로 강제 전환하는 것을 금지하고 있어(공지 2674), 눌러서 가는 안내만 만듭니다.", "",
           "> 이 안내는 사람에게만 통합니다. 검색엔진에는 두 곳에 같은 글이 있는 것으로 보입니다.",
           "> 티스토리는 글마다 canonical 을 지정할 수 없어 이 부분은 어쩔 수 없습니다.",
           "> 티스토리를 살려 두기로 하셨으니 감수하는 쪽입니다.", "",
           "| 티스토리 | 제목 | 원문 | 새 주소 |", "|---:|---|---|---|"]
    for r in rows:
        out.append(f"| {r['id']} | {html.escape(r['title'])[:40]} | "
                   f"[원문](https://dhkim.tistory.com/{r['id']}) | [새 글]({r['url']}) |")
    out += ["", "---", "", "## 붙여넣을 것", ""]
    for r in rows:
        label = r["url"].replace("https://", "").rstrip("/")
        out += [f"### {r['id']} — {r['title']}", "",
                "```html", CARD.format(url=r["url"], label=label), "```", ""]

    pathlib.Path(a.out).write_text("\n".join(out), encoding="utf-8")
    print(f"{len(rows)}편 -> {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
