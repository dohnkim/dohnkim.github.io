남은 작업

1. ~~Jekyll 잔재 삭제~~ — 완료 (2026-08-24, 커밋 df1e1fe).
   원본은 `jekyll-final` 태그에 그대로 있습니다.

   **저장소에 라이선스 파일이 없습니다.** 지운 LICENSE는 제거된 Minimal Mistakes 테마의
   것(Michael Rose, MIT)이었습니다. 교수님 글에 적용할 라이선스를 넣으실지 판단해 주세요.

2. ~~PaperMod → Blowfish 테마 교체 및 재디자인~~ — 완료 (2026-08-24, 커밋 대기).

   확인해 주셨으면 하는 것:

   - **`content/about.md`** — 제가 쓴 초안입니다. 현재 소속을 "제주대학교"로 적었는데
     근거가 이메일 도메인뿐이고, 블로그 글의 서명은 모두 인하대학교 시절(2017~2019)의
     것입니다. 직함·학위·경력은 근거가 없어 비워 두었습니다. 파일 맨 위 주석에
     추정한 부분을 표시해 두었습니다.
   - **각 글의 `summary`** — 13편 전부에 제가 요약문 초안을 넣었습니다. 목록 카드에
     그대로 노출되므로 표현을 확인해 주세요.
   - **로고** — `static/images/dhkim_bw.jpeg`(1080×1305 세로)를 정사각으로 잘라
     `assets/img/logo.png`(256px)로 만들고 원형으로 표시하고 있습니다.
     다른 이미지를 쓰고 싶으시면 이 파일만 교체하면 됩니다.

   보류한 것 (지시하시면 진행):

   - **태그 표기 통일.** 21개 중 18개가 1편짜리이고 소스 표기가 뒤섞여 있어
     (`fvcom` vs `WRF` vs `DeepLearning`) 태그 페이지에 `Fvcom`, `Pytorch`, `Netcdf`
     처럼 나옵니다. 콘텐츠 수정이라 임의로 하지 않았습니다.

3. 교수님이 직접 하셔야 하는 것: GitHub 저장소 Settings → Pages 에서 source를
   "GitHub Actions" 로 변경. 이걸 안 하면 워크플로가 돌아도 배포되지 않습니다.
   워크플로는 master push 에만 걸려 있어서, 지금 `hugo` 브랜치를 밀어도
   프로덕션은 바뀌지 않습니다.

---

로컬 미리보기: `~/.local/bin/hugo server -D` 후 http://localhost:1313
(PATH에 없으면 `export PATH="$HOME/.local/bin:$PATH"`)

주의: `hugo server`를 켜 둔 채 `hugo --minify`를 돌리면 서버가 `public/`에
자기 출력(비압축, baseURL이 localhost)을 섞어 씁니다. 검증 빌드 전에는 서버를 끄세요.
