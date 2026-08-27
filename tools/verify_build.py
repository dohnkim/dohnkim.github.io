#!/usr/bin/env python3
"""빌드 결과를 검사한다. 실패하면 0이 아닌 값으로 끝난다.

이 저장소의 위험은 빌드 실패가 아니라 **조용한 콘텐츠 소실**이다.
goldmark 의 unsafe 를 끄면 손으로 쓴 HTML 130여 개가 사라지지만 빌드는 성공하고,
수식 구분자에 $ 를 넣으면 셸 변수가 수식으로 먹히지만 역시 빌드는 성공한다.

그래서 기대값을 상수로 박지 않고 **원본에서 유도한다**. 글이 늘거나 줄어도 안 깨진다.
"""
import argparse, glob, html, os, pathlib, re, sys, urllib.parse

FAIL, WARN = [], []


def fail(msg):  FAIL.append(msg)
def warn(msg):  WARN.append(msg)


def published_pages(content: pathlib.Path):
    """(원본 md 경로, 빌드된 html 경로) 목록. 초안은 뺀다."""
    out = []
    for f in sorted(content.rglob("*.md")):
        if f.name == "_index.md":
            continue
        src = f.read_text(encoding="utf-8")
        if re.search(r"^draft:\s*true\s*$", src, re.M):
            continue
        slug = re.search(r'^slug:\s*"?(.*?)"?\s*$', src, re.M)
        date = re.search(r"^date:\s*(\d{4})-(\d{2})", src, re.M)
        if not (slug and date):
            continue
        out.append((f, src, f"{date.group(1)}/{date.group(2)}/{slug.group(1)}"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", default="public")
    ap.add_argument("--content", default="content")
    a = ap.parse_args()
    pub, content = pathlib.Path(a.public), pathlib.Path(a.content)

    if not pub.is_dir():
        print(f"빌드 결과가 없다: {pub}", file=sys.stderr)
        return 2

    htmls = {p: p.read_text(encoding="utf-8", errors="replace") for p in pub.rglob("*.html")}
    allhtml = "\n".join(htmls.values())

    # 1. 개발 서버 오염 --------------------------------------------------
    # hugo server 를 켠 채 hugo 를 돌리면 public/ 에 livereload 가 주입된 채로 섞인다.
    n = sum(1 for t in htmls.values() if "livereload" in t)
    (fail if n else print)(f"1. livereload 주입 {n}개" if n else "1. 개발서버 오염 없음")

    # 2. 초안 유출 ------------------------------------------------------
    leaked = []
    for f in content.rglob("*.md"):
        src = f.read_text(encoding="utf-8")
        if not re.search(r"^draft:\s*true\s*$", src, re.M):
            continue
        slug = re.search(r'^slug:\s*"?(.*?)"?\s*$', src, re.M)
        date = re.search(r"^date:\s*(\d{4})-(\d{2})", src, re.M)
        if slug and date and (pub / date.group(1) / date.group(2) / slug.group(1) / "index.html").exists():
            leaked.append(f.name)
        elif not slug and (pub / f.stem / "index.html").exists():
            leaked.append(f.name)
    (fail if leaked else print)(f"2. 초안이 발행됨: {leaked}" if leaked else "2. 초안 유출 없음")

    pages = published_pages(content)

    # 3. 손으로 쓴 HTML 태그이 살아남았는지 --------------------------------
    # 기대값을 상수로 두지 않고 원본과 대조한다. 마크다운의 hard break 등으로
    # 렌더 결과가 더 많을 수는 있어도, 원본보다 적으면 무언가 먹힌 것이다.
    lost = []
    for f, src, rel in pages:
        h = htmls.get(pub / rel / "index.html")
        if h is None:
            fail(f"3. 발행되지 않은 공개 글: {f.name}")
            continue
        body = src.split("---", 2)[-1]
        for tag in ("<center", "<iframe", "<table", "<br"):
            a_, b_ = body.count(tag), h.count(tag)
            if b_ < a_:
                lost.append(f"{f.name} {tag} 원본 {a_} > 렌더 {b_}")
    (fail if lost else print)(f"3. 원시 HTML 소실: {lost[:5]}" if lost else
                             f"3. 원시 HTML 보존 ({len(pages)}편 대조)")

    # 4. 수식 ------------------------------------------------------------
    # passthrough 구분자 개수와 <math> 개수가 같아야 한다. $…$ 는 구분자가 아니므로
    # 셸 변수 $VAR 가 수식으로 먹히면 이 검사가 아니라 빌드가 먼저 깨진다.
    bad = []
    for f, src, rel in pages:
        h = htmls.get(pub / rel / "index.html", "")
        body = src.split("---", 2)[-1]
        want = len(re.findall(r"\\\(", body)) + len(re.findall(r"\\\[", body)) + body.count("$$") // 2
        got = len(re.findall(r"<math", h))
        if want != got:
            bad.append(f"{f.name} 구분자 {want} != <math> {got}")
    (fail if bad else print)(f"4. 수식 불일치: {bad}" if bad else "4. 수식 개수 일치")

    # 5. 이미지 참조가 전부 파일로 해석되는가 -------------------------------
    miss = set()
    for t in htmls.values():
        for m in re.findall(r'src="?(/images/[^"> )]+)', t):
            if not (pub / urllib.parse.unquote(m).lstrip("/")).is_file():
                miss.add(m)
    (fail if miss else print)(f"5. 깨진 이미지 참조 {len(miss)}개: {sorted(miss)[:5]}" if miss
                             else "5. 이미지 참조 전부 해석됨")

    # 6. 내부 링크 -------------------------------------------------------
    # /2019/12/AJP/ 같은 정식 주소뿐 아니라 /JuNo/ 처럼 짧은 별칭 형태도 본다.
    # 처음에는 /YYYY/MM/ 로만 걸러서, 공개 글이 초안을 가리키던 /JuNo/ 를 놓쳤다.
    dead = []
    for f, src, _ in pages:
        for m in re.finditer(r"\]\((/[^)#?\s]*)\)", src):
            u = urllib.parse.unquote(m.group(1))
            if u.startswith(("/images/", "/fonts/", "/css/", "/js/")):
                continue
            if (pub / u.strip("/") / "index.html").is_file() or (pub / u.strip("/")).is_file():
                continue
            dead.append(f"{f.name} -> {m.group(1)}")
    (fail if dead else print)(f"6. 깨진 내부 링크: {dead[:5]}" if dead else "6. 내부 링크 전부 해석됨")

    # 7. 별칭이 실제로 리다이렉트를 내보내는가 -------------------------------
    broke = []
    for f, src, _ in pages:
        m = re.search(r"^aliases:\s*\[(.*)\]\s*$", src, re.M)
        for al in re.findall(r'"([^"]+)"', m.group(1)) if m else []:
            p = pub / urllib.parse.unquote(al).strip("/") / "index.html"
            if not p.is_file() or "refresh" not in p.read_text(encoding="utf-8", errors="replace").lower():
                broke.append(f"{f.name} -> {al}")
    (fail if broke else print)(f"7. 동작하지 않는 별칭: {broke[:5]}" if broke else "7. 별칭 전부 리다이렉트")

    # 8. 외부 CDN 잔존 ----------------------------------------------------
    cdn = sorted({h for h in re.findall(r"https?://([\w.-]*(?:daumcdn|kakaocdn)[\w.-]*)", allhtml)})
    (fail if cdn else print)(f"8. 티스토리 CDN 잔존: {cdn}" if cdn else "8. 외부 CDN 잔존 없음")

    # 9. 들여쓴 코드 블록 --------------------------------------------------
    # 이관 코퍼스에는 <pre> 가 원래 하나도 없다. 렌더 결과의 <pre> 는 전부
    # 우리가 손으로 감싼 것이거나, &nbsp; 들여쓰기가 만든 사고다.
    for f, src, rel in pages:
        if "tistory_id:" not in src:
            continue
        h = htmls.get(pub / rel / "index.html", "")
        art = h[h.find("<article"):h.rfind("</article>")]
        want = src.count("```") // 2
        got = len(re.findall(r"<pre", art))
        if got != want:
            fail(f"9. {f.name}: 펜스 {want} != <pre> {got} (들여쓰기 사고 의심)")
    if not any(x.startswith("9.") for x in FAIL):
        print("9. 이관 글의 코드 블록 개수 일치")

    # 10. 고아 이미지 (경고만) ---------------------------------------------
    refs = set()
    for f in list(content.rglob("*.md")) + list(pathlib.Path("layouts").rglob("*.html")) + [pathlib.Path("hugo.yaml")]:
        if f.exists():
            refs |= {urllib.parse.unquote(x) for x in
                     re.findall(r"/images/[^\s)\"'<>]+", f.read_text(encoding="utf-8", errors="replace"))}
    static = pathlib.Path("static/images")
    orph = sorted("/" + str(p).split("static/", 1)[1] for p in static.rglob("*")
                  if p.is_file() and "/" + str(p).split("static/", 1)[1] not in refs)
    (warn if orph else print)(f"10. 참조되지 않는 이미지 {len(orph)}장: {orph[:5]}" if orph
                              else "10. 고아 이미지 없음")

    print()
    for w in WARN:
        print(f"경고: {w}")
    if FAIL:
        print(f"\n실패 {len(FAIL)}건:", file=sys.stderr)
        for x in FAIL:
            print(f"  {x}", file=sys.stderr)
        return 1
    print(f"모든 검사 통과 (공개 글 {len(pages)}편)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
