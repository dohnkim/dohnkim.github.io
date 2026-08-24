#!/usr/bin/env python3
"""티스토리 공식 백업 zip을 읽어 manifest.json 을 만든다.

백업 구조:  dhkim-1-1/<id>/<id>-<제목>.html  (+ 선택적 <id>/img/*)
각 HTML 에 <title>, <p class="category">, <p class="date">, <p class="tags">,
그리고 본문 <div class="contents_style"> 가 들어 있다.

이 스크립트는 판단하지 않는다 — 사실만 뽑는다. 선별은 triage.py 가 한다.
"""
import argparse, hashlib, html, json, pathlib, re, sys, unicodedata

CONTENT_MARK = '<div class="contents_style">'


def text_of(fragment: str) -> str:
    """태그를 걷어내고 공백을 정규화한 순수 텍스트."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def field(src: str, cls: str) -> str:
    m = re.search(r'class="%s"[^>]*>(.*?)</' % cls, src, re.S)
    return text_of(m.group(1)) if m else ""


def parse_tags(src: str) -> list[str]:
    """<p class="tags"> 안은 '#태그1 #태그2' 형식. # 로 잘라야 한다 (공백은 태그 안에도 있다)."""
    m = re.search(r'class="tags"[^>]*>(.*?)</(?:p|div|ul)>', src, re.S)
    if not m:
        return []
    raw = text_of(m.group(1))
    return [t.strip() for t in raw.split("#") if t.strip()]


def slugify(title: str, keep_punct: bool = False) -> str:
    """티스토리의 /entry/<슬러그> 규칙: 문장부호를 제거하고 공백을 '-' 로.

    실측(2026-08-24): 백업 파일명은 괄호를 남기지만 실제 /entry/ 주소는 괄호가 없다.
      /entry/인공신경망-딥러닝(Deep-Learning)을-…  -> 404
      /entry/인공신경망-딥러닝Deep-Learning을-…    -> 200
    """
    s = unicodedata.normalize("NFC", title).strip()
    if not keep_punct:
        # 한글/라틴/숫자/공백/하이픈만 남긴다
        s = re.sub(r"[^\w\s\-]", "", s, flags=re.UNICODE)
        s = s.replace("_", "")
    s = re.sub(r"\s+", "-", s)
    return re.sub(r"-{2,}", "-", s).strip("-")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--backup", required=True, help="압축을 푼 백업 디렉터리 (dhkim-1-1)")
    ap.add_argument("--out", required=True, help="manifest.json 경로")
    a = ap.parse_args()

    root = pathlib.Path(a.backup)
    if not root.is_dir():
        sys.exit(f"백업 디렉터리가 없다: {root}")

    posts = []
    for d in sorted((p for p in root.iterdir() if p.is_dir() and p.name.isdigit()),
                    key=lambda p: int(p.name)):
        pid = int(d.name)
        files = sorted(d.glob("*.html"))
        if not files:
            print(f"  경고: {pid} 에 html 이 없다", file=sys.stderr)
            continue
        f = files[0]
        src = f.read_text(encoding="utf-8", errors="replace")

        if CONTENT_MARK not in src:
            print(f"  경고: {pid} 에 contents_style 이 없다", file=sys.stderr)
        body = src.split(CONTENT_MARK, 1)[-1]

        m = re.search(r"<title>(.*?)</title>", src, re.S)
        title = html.unescape(m.group(1)).strip() if m else f.stem

        body_text = text_of(body)
        imgs = sorted(x.name for sub in ("img", "file") if (d / sub).is_dir()
                      for x in (d / sub).iterdir())
        youtube = sorted(set(re.findall(r"youtube\.com/embed/([\w-]+)", body)))
        remote_img = sorted(set(re.findall(r'src="(https?://[^"]+)"', body)))
        remote_img = [u for u in remote_img if "youtube" not in u]
        links = sorted(set(re.findall(r'href="([^"]+)"', body)))

        posts.append({
            "id": pid,
            "title": title,
            "category": field(src, "category"),
            "date": field(src, "date"),
            "tags": parse_tags(src),
            "html": str(f.relative_to(root)),
            "slug": slugify(title),
            "entry_slug": slugify(title),          # /entry/ 별칭용 (문장부호 제거)
            "local_images": imgs,
            "remote_images": remote_img,
            "youtube": youtube,
            "links": links,
            "text_len": len(body_text),
            # 중복 판정용: 제목·본문·영상·링크를 모두 넣는다.
            # 본문 텍스트만 쓰면 /4 /5 /7 처럼 문구가 같고 영상이 다른 글을 잘못 묶는다.
            "fingerprint": hashlib.md5(
                ("|".join([title, body_text, ",".join(youtube), ",".join(links)])).encode()
            ).hexdigest(),
            "has_uppercase_markup": bool(re.search(r"<(P|DIV|TABLE|FONT|HR|A|TD|UL|OL|LI|B|U)[ >]", body)),
            "has_table": "<TABLE" in body.upper(),
            "has_backtick": "`" in body_text,
            "has_dead_host": bool(re.search(r"(data|home|nas)\.dhkim\.info", body)),
        })

    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(posts, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(posts)}편 -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
