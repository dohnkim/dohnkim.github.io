#!/bin/sh
# content/posts/AI_AGCM.md 의 본문을 원문에서 다시 만든다.
# 앞머리(front matter ~ 인용 안내)는 손으로 쓴 것이라 건드리지 않고, "## Abstract"
# 부터를 갈아 끼운다.
#
#   sh tools/jats/rebuild-AI_AGCM.sh
#
# beautifulsoup4 + lxml 이 필요하다. 사이트 빌드에는 필요 없는 일회성 도구다.
set -eu
cd "$(dirname "$0")/../.."

XML=${XML:-/tmp/atmos-2025-35-2-263.xml}
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
# doi:10.14191/Atmos.2025.35.2.263 은 koreascience 로 가지만 거기엔 PDF 뿐이다.
# 한국기상학회의 조판 플랫폼에 JATS 원본이 있다.
URL='https://j-komes.or.kr/xml/45268/45268.xml'

[ -f "$XML" ] || curl -sL -A "$UA" "$URL" -o "$XML"

MAP=$(i=1; while [ $i -le 8 ]; do printf 'f%03d=fig%02d.webp,' "$i" "$i"; i=$((i+1)); done | sed 's/,$//')

python3 tools/jats2md.py "$XML" \
  --img-prefix /images/AI_AGCM \
  --img-map "$MAP" \
  --id-prefix ATMOS_2025_v35n2_263_ \
  --math tools/jats/atmos-2025-35-2-263-math.json > /tmp/agcm-body.md

python3 - <<'PY'
import pathlib
p = pathlib.Path("content/posts/AI_AGCM.md")
p.write_text(p.read_text().split("## Abstract", 1)[0] +
             pathlib.Path("/tmp/agcm-body.md").read_text())
PY
echo "본문을 다시 만들었다. hugo --minify 후 python3 tools/verify_build.py 로 확인할 것."
# 그림은 웹 페이지의 800 px 판이 아니라 PDF(https://j-komes.or.kr/xml/45268/45268.pdf)에서
# `pdfimages -all` 로 뽑은 원본(1024~2362 px)을 1600 px, quality 88 webp 로 줄인 것이다.
# 추출 순서가 곧 Fig. 1~8 순서다 (가로세로비로 대조 확인).
