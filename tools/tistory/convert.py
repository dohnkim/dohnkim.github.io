#!/usr/bin/env python3
"""티스토리 백업 HTML -> Hugo 마크다운.

소스가 웹이든 백업 zip이든 상관없이 동작하도록, 입력은 "본문 HTML 조각 + 메타"로 한정한다.

이 블로그의 HTML은 2004~2019년에 걸쳐 세 세대(구형 대문자 태그 / TinyMCE / HWP 붙여넣기)가
섞여 있고 상당수가 깨져 있다. 아래 방어들은 전부 실제 글에서 확인한 문제에 대한 것이다.
"""
import argparse, html as _html, json, os, pathlib, re, shutil, sys, urllib.parse
from bs4 import BeautifulSoup, Comment, NavigableString
from markdownify import MarkdownConverter

# HTML5 요소 + 이 코퍼스에 실제로 쓰인 레거시 요소.
KNOWN = set("""a abbr address area article aside audio b base bdi bdo blockquote body br button
canvas caption cite code col colgroup data datalist dd del details dfn dialog div dl dt em embed
fieldset figcaption figure footer form h1 h2 h3 h4 h5 h6 head header hgroup hr html i iframe img
input ins kbd label legend li link main map mark menu meta meter nav noscript object ol optgroup
option output p param picture pre progress q rp rt ruby s samp script section select slot small
source span strong style sub summary sup table tbody td template textarea tfoot th thead time
title tr track u ul var video wbr center font marquee big strike tt nobr blink""".split())

# Word/VML 네임스페이스 쓰레기 — 지운다(이스케이프하지 않는다).
NS_JUNK = re.compile(r"</?[a-z]+:[A-Za-z][\w.-]*[^>]*>", re.I)
TAGLIKE = re.compile(r"<(/?)([A-Za-z][\w:.\-]*)([^>]*?)>")
# 응답하지 않는 것으로 확인된 호스트(2026-08-24). 링크는 살리되 클릭은 막는다.
DEAD_HOSTS = ("data.dhkim.info", "home.dhkim.info", "nas.dhkim.info",
              "naray.dhkim.info", "www.ccsm.ucar.edu")


def preescape_unknown_tags(src: str) -> tuple[str, list[str]]:
    """`#include <coreiohst.h>` 처럼 이스케이프되지 않은 <...> 를 파서가 먹어 버린다.

    확인된 피해: /25 <coreiohst.h>, /10 <strongr>, /102 <Zeroboard>.
    파싱 전에 텍스트로 되돌린다.
    """
    eaten = []

    def sub(m):
        name = m.group(2)
        if name.lower() in KNOWN:
            return m.group(0)
        eaten.append(name)
        return _html.escape(m.group(0))

    return TAGLIKE.sub(sub, src), eaten



def clean_href(href: str, warn: list[str]) -> str | None:
    """20년 된 HTML에는 깨진 URL이 섞여 있다 (예: ftp://podaac.jpl.nasa.gov%3e/ — '>' 가 들어감).

    Hugo 의 render-link 훅이 urls.Parse 로 파싱하다 실패하면 **빌드 전체가 죽는다**.
    고칠 수 있으면 고치고, 못 고치면 링크를 풀어 텍스트로 남긴다. None 이면 링크 해제.
    """
    h = (href or "").strip().rstrip(">)")
    h = re.sub(r"(?:%3[eE])+/?$", "/", h)
    if not h:
        return None
    try:
        urllib.parse.urlsplit(h)
    except ValueError:
        warn.append(f"파싱 불가 URL — 링크 해제: {href[:80]}")
        return None
    if re.search(r"%(?![0-9A-Fa-f]{2})", h):        # 잘못된 % 이스케이프
        warn.append(f"잘못된 % 이스케이프 — 링크 해제: {href[:80]}")
        return None
    return h

def normalize(soup: BeautifulSoup, pid: int, warn: list[str]) -> None:
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()

    # 접기(more..) 매크로 19편. 버튼만 지우고 내용은 펼쳐서 살린다.
    # 숨김 요소를 통째로 지우면 /25 /26 은 빈 파일이 된다.
    for b in soup.select("button.btn_more, button.btn_less, .btn_toggle_moreless, .txt_fold"):
        b.decompose()
    for d in soup.select(".moreless_content, .moreless"):
        d.unwrap()

    for t in soup.find_all(["script", "style"]):
        t.decompose()

    for a in soup.find_all("a"):
        # 티스토리가 모든 레거시 링크에 넣은 "[url]로 이동합니다." — 마크다운 링크 제목이 되어 시끄럽다.
        a.attrs.pop("title", None)
        a.attrs.pop("target", None)

    for tag in soup.find_all(True):
        for attr in list(tag.attrs):
            if attr.startswith("data-") or attr in ("class", "id", "onclick", "align", "border",
                                                    "cellpadding", "cellspacing", "valign"):
                del tag.attrs[attr]
        # style 은 버리되 색 지정은 살린다 — /260 은 "새로 추가된 부분은 녹색"이라고
        # 본문에서 스스로 설명한다. 색을 지우면 그 문장이 거짓말이 된다.
        st = tag.attrs.get("style", "")
        if st:
            colors = [d for d in st.split(";") if re.match(r"\s*(color|background-color)\s*:", d)]
            if colors:
                tag.attrs["style"] = ";".join(d.strip() for d in colors)
            else:
                del tag.attrs["style"]

    for f in soup.find_all("font"):
        if f.get("color"):
            f.name = "span"
            f.attrs = {"style": f"color:{f['color']}"}
        else:
            f.unwrap()

    # 1칸짜리 레이아웃 테이블은 글자 담는 상자일 뿐이다. 진짜 표만 남긴다.
    for tb in soup.find_all("table"):
        cells = tb.find_all(["td", "th"])
        if len(cells) <= 1:
            tb.unwrap() if tb.parent else None
            for x in tb.find_all(["tbody", "thead", "tr", "td", "th", "colgroup", "col"]):
                x.unwrap()
    # 언랩 후 남은 껍데기 정리
    for name in ("tbody", "thead", "colgroup", "col"):
        for x in soup.find_all(name):
            if not x.find(["td", "th"]):
                x.unwrap()

    # 티스토리 이미지 정렬 div -> 저장소가 이미 쓰고 있는 <center> 관례로
    for d in soup.select("div.imageblock, span.imageblock"):
        if "center" in " ".join(d.get("class", []) or []) or True:
            d.name = "center"
            d.attrs = {}

    # 장식용 '###' 이 마크다운 제목으로 승격되는 것을 막는다. <h3> 에서 나온 진짜 제목과
    # 구별하려면 변환 전에 텍스트 단계에서 이스케이프해야 한다. (/259 /260)
    for node in list(soup.find_all(string=True)):
        if node.parent.name in ("code", "pre"):
            continue
        # &nbsp; 로 만든 들여쓰기는 마크다운에서 코드 블록이 된다. 한 칸으로 눌러 둔다.
        fixed = re.sub("\u00a0+", " ", str(node))
        fixed = re.sub(r"(^|\n)(\s*)(#{1,6})(?=\s|\S)", r"\1\2\\\3", fixed)
        if fixed != str(node):
            node.replace_with(NavigableString(fixed))

    for img in soup.find_all("img"):
        if img.get("alt") in ("사용자 삽입 이미지", "", None):
            img.attrs.pop("alt", None)
        for junk in ("width", "height", "filename", "filemime", "srcset", "onload", "actualwidth"):
            img.attrs.pop(junk, None)


class Conv(MarkdownConverter):
    def __init__(self, pid, imgmap, warn, **kw):
        super().__init__(**kw)
        self.pid, self.imgmap, self.warn = pid, imgmap, warn

    def convert_img(self, el, text, parent_tags=None):
        src = (el.get("src") or "").strip().rstrip(">")
        alt = (el.get("alt") or "").strip()
        # 백업은 본문 이미지를 img/ 에, 첨부파일을 file/ 에 나눠 넣는다.
        # file/ 쪽도 실제로는 전부 그림이라 같은 곳에 둔다. (218, 236, 237, 272)
        if src.startswith(("./img/", "img/", "./file/", "file/")):
            name = src.split("/")[-1]
            return f"![{alt}](/images/tistory/{self.pid}/{name})"
        if any(h in src for h in DEAD_HOSTS) or src.startswith(("http://dhkim.info", "http://www.dhkim.info")):
            self.warn.append(f"이미지 소실: {src}")
            return f"\n\n<!-- 원본 이미지 소실: {src} -->\n\n"
        self.warn.append(f"알 수 없는 이미지 출처: {src}")
        return f"![{alt}]({src})"

    def convert_a(self, el, text, parent_tags=None):
        href = clean_href(el.get("href"), self.warn)
        if href is None:
            return text
        el["href"] = href
        if any(h in href for h in DEAD_HOSTS):
            self.warn.append(f"죽은 링크: {href}")
            # 클릭되는 썩은 링크는 내보내지 않되 정보는 남긴다.
            return f"{text} (`{href}` — 링크 소실)"
        return super().convert_a(el, text, parent_tags)

    def convert_iframe(self, el, text, parent_tags=None):
        src = el.get("src") or ""
        m = re.search(r"youtube\.com/embed/([\w-]+)", src)
        if m:
            return f'\n\n<iframe width="560" height="315" src="https://www.youtube.com/embed/{m.group(1)}" title="YouTube" frameborder="0" allowfullscreen></iframe>\n\n'
        return ""


def reescape_stray_tags(md: str, warn: list[str]) -> str:
    """복원한 <coreiohst.h> 같은 텍스트가 goldmark 에서 다시 HTML 로 먹히지 않게 감싼다.

    unsafe: true 라서 마크다운에 남은 <알수없는태그> 는 렌더 시 조용히 사라진다.
    """
    def sub(m):
        if m.group(2).lower() in KNOWN:
            return m.group(0)
        # <http://…> / <mailto:…> / <a@b> 는 마크다운 자동링크지 태그가 아니다.
        if re.match(r"<[A-Za-z][\w+.-]*:", m.group(0)) or "@" in m.group(0):
            return m.group(0)
        warn.append(f"태그처럼 보이는 텍스트를 코드로 감쌈: {m.group(0)[:60]}")
        return "`" + m.group(0) + "`"
    return TAGLIKE.sub(sub, md)


def postprocess(md: str, warn: list[str]) -> str:
    md = re.sub(r" ", " ", md)
    md = reescape_stray_tags(md, warn)
    # 텍스트에서 온 대시 줄이 앞 문단을 삼켜 setext 제목이 되는 것을 막는다.
    md = re.sub(r"(?<=\S)\n(-{3,}[ \t]*)$", r"\n\n\1", md, flags=re.M)
    # 줄머리 4칸 이상은 마크다운에서 코드 블록이 된다. 이 코퍼스에는 <pre> 가 하나도
    # 없으므로 들여쓴 코드 블록은 전부 &nbsp; 가 만든 사고다.
    # 목록 이어쓰기는 들여쓰기가 정상이지만, 목록 밖의 4칸 이상 들여쓰기는
    # 이 코퍼스에 <pre> 가 하나도 없다는 점에서 전부 사고다.
    out, in_list = [], False
    for line in md.split("\n"):
        stripped = line.lstrip()
        if not stripped:
            pass                                  # 빈 줄은 목록 상태를 유지한다
        elif re.match(r"^([-*]|\d+\.)\s", stripped) and len(line) - len(stripped) < 4:
            in_list = True
        elif len(line) - len(stripped) == 0:
            in_list = False
        if re.match(r"^[ \t]{4,}\S", line) and not in_list:
            line = stripped
            warn.append("목록 밖 들여쓰기를 폄 (코드 블록 오인 방지)")
        out.append(line)
    md = "\n".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def convert_one(pid: int, body_html: str, imgdir: pathlib.Path | None,
                outimg: pathlib.Path) -> tuple[str, dict]:
    warn: list[str] = []
    body_html = NS_JUNK.sub("", body_html)                     # <o:p>, <v:path> 등
    body_html, eaten = preescape_unknown_tags(body_html)
    if eaten:
        warn.append(f"태그로 오인될 뻔한 텍스트 복구: {sorted(set(eaten))}")
    # 티스토리가 소스에 넣어 둔 이스케이프를 되돌린다. 여기서 풀어야 마크다운 작성기가
    # 정확히 한 번만 이스케이프한다. (\$HYCOMHOME 7편, \` 1편)
    body_html = body_html.replace("\\$", "$").replace("\\`", "`")

    soup = BeautifulSoup(body_html, "lxml")
    normalize(soup, pid, warn)

    for sub in ("img", "file"):
        d = (imgdir.parent / sub) if imgdir else None
        if not (d and d.is_dir()):
            continue
        dest = outimg / str(pid)
        dest.mkdir(parents=True, exist_ok=True)
        for f in sorted(d.iterdir()):
            if f.is_file():
                shutil.copy2(f, dest / f.name)

    md = Conv(pid, {}, warn, heading_style="ATX", bullets="-",
              escape_underscores=False, escape_asterisks=False,
              strip=["span"]).convert_soup(soup)
    md = postprocess(md, warn)

    src_text = re.sub(r"\s+", " ", soup.get_text(" ")).strip()
    md_text = re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", " ", md, flags=re.S)).strip()
    ratio = (len(md_text) / len(src_text)) if src_text else 1.0
    return md, {"id": pid, "warn": warn, "src_len": len(src_text),
                "md_len": len(md_text), "ratio": round(ratio, 3)}
