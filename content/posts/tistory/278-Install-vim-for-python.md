---
title: "Install vim for python"
author: 김동훈
date: 2015-05-29T15:43:17+09:00
tags: [개발환경]
slug: "Install-vim-for-python"
aliases: ["/278/", "/entry/Install-vim-for-python/"]
draft: true
tistory_id: 278
needs_review: "codeblocks"   # 셸 명령이 평문이라 코드 블록으로 감싸야 함
---

시스템에 설치되어 있는 기본 vi를 보존하기 위하여,  
새로운 vim은 $HOME/local에 설치하는 것으로 설명합니다.

1. % wget ftp://ftp.vim.org/pub/vim/unix/vim-7.4.tar.bz2
2. % cd $HOME/local ; tar -xvjf vim-7.4.tar.bz2 ; cd vim74
3. % ./configure --prefix=$HOME/local  
   --with-features=big # multi-byte features for Hangul  
   --enable-perlinterp=yes  
   --enable-pythoninterp=yes  
   --enable-python3interp=yes  
   --enable-rubyinterp=yes  
   --enable-luainterp=yes  
   --enable-multibyte  
   --enable-hangulinput  
   --with-x
4. % make VIMRCLOC=$HOME/local VIMRUNTIMEDIR=$HOME/local/vim74 MAKE="make -e"
5. % make install ; make distclean

vim에서 python을 지원하는지는 "vim --version"으로 확인해 보면 됩니다.
