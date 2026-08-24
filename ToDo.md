남은 작업 — 승인이 필요합니다

1. ~~Jekyll 잔재 삭제~~ — 완료 (2026-08-24). `git rm -r`로 아래를 삭제했습니다.

   _config.yml  Gemfile  Gemfile.lock  Rakefile  banner.js  package-lock.json
   staticman.yml  _layouts/ _includes/ _sass/ _data/ _pages/ _posts/ _drafts/
   index.html  404.html  about.md  LICENSE  assets/

   삭제 후 `hugo --minify` 재빌드 및 CLAUDE.md의 검증 항목을 모두 통과했습니다
   (이미지 75개 참조·누락 0, MMdata의 `<math>` 9개·다른 글 0개, 레거시 별칭 10개 모두 리다이렉트).
   원본은 `jekyll-final` 태그에 그대로 있습니다.

   LICENSE는 제거된 Minimal Mistakes 테마의 것(Michael Rose, MIT)이라 같이 지웠습니다.
   **지금 저장소에는 라이선스 파일이 없습니다.** 교수님 글에 적용할 라이선스를 넣으실지 판단해 주세요.

2. 커밋은 하지 않았습니다. 요청하시면 커밋하겠습니다. 되돌리려면 `git checkout master` 또는 `jekyll-final` 태그를 쓰시면 됩니다.

3. 교수님이 직접 하셔야 하는 것: GitHub 저장소 Settings → Pages에서 source를 "GitHub Actions" 로 변경. 이걸 안 하면 워크플로가 돌아도 배포되지 않습니다. 워크플로는 master push에만 걸어두어서, 이 브랜치를 밀어도 프로덕션이 바뀌지 않습니다.

Hugo는 ~/.local/bin/hugo에 설치했습니다. PATH에 없으면 export PATH="$HOME/.local/bin:$PATH"를 셸 설정에 추가하세요.

로컬에서 직접 보시려면 ~/.local/bin/hugo server -D 후 http://localhost:1313 입니다.
