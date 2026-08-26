---
title: "Steps to install tmux"
description: "tmux 설치 절차. libevent와 ncurses부터 Cygwin과 Linux 각각의 경우로 나누어 정리했습니다."
summary: "tmux 설치 절차. libevent와 ncurses부터 Cygwin과 Linux 각각의 경우로 나누어 정리했습니다."
author: 김동훈
date: 2014-01-05T15:05:00+09:00
tags: [프로그래밍]
slug: "Steps-to-install-tmux"
aliases: ["/276/", "/entry/Steps-to-install-tmux/"]
tistory_id: 276
---

1. Install libevent

1. browse http://libevent.org and download the latest version of libevent.
```bash
tar zxf libevent.tar.gz
cd libevent
./configure --prefix=/usr/local
make && make install
```

2. Install ncurses

1. browse http://ftp.gnu.org/gnu/ncurses and download the latest version of ncurses.
```bash
tar zxf ncurses.tar.gz
cd ncurses
./configure --prefix=/usr/local
make && make install
```

3. Install tmux

1. Cygwin :

1. install autoconf, automake, and pkg-config to cygwin if not.
```bash
git clone http://git.code.sf.net/p/tmux/tmux-code tmux-tmux-code
cd tmux-tmux-code
```
4. ./autogen.sh (will see many warnings; if it complains about \r not found, convert autogen.sh to use Unix line endings with mv autogen.sh temp.sh; dos2unix -o autogen.sh temp.sh)
5. run "./configure --prefix=/usr/local" if failed to make Makefile
```bash
CFLAGS="-I/usr/local/include/ncurses" ./configure --prefix=/usr/local
make && make install
```

2. Linux or Unix :

1. browse http://tmux.sourceforge.net and download the latest version of tmux.
```bash
tar zxf tmux.tar.gz
cd tmux
CFLAGS="-I/usr/local/include -I/usr/local/include/ncurses"
LDFLAGS="-L/usr/local/lib"
./configure --prefix=/usr/local
make && make install
```

4. Configure tmux

1. to use the [Solarized](http://ethanschoonover.com/solarized) color scheme, see [here](https://github.com/mavnn/mintty-colors-solarized).
2. to manually adjust colors, fonts, cursor shape, and more right-click the window title bar and select "Options...".
3. create a .tmux.conf file include at least this line so the mouse and arrow keys can be used to switch panes:  
   `set -sg escape-time 250`
4. for more information about tmux configuration, see [here](http://ociweb.com/mark/tmux/settJan2013.html).
