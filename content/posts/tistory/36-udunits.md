---
title: "udunits"
description: "udunits 1.11.6을 Digital Unix에 포팅해 설치하는 절차."
summary: "udunits 1.11.6을 Digital Unix에 포팅해 설치하는 절차."
author: 김동훈
date: 2006-04-17T23:07:48+09:00
tags: [개발환경, 수치모델]
slug: "udunits"
aliases: ["/36/", "/entry/udunits/"]
tistory_id: 36
---

- **udunits-1.11.6을 Digital Unix v4.0D에 porting하는 법**  

우선 udunits를 설치하기 전에 perl을 설치해야 하는데 현재 최신 버전은 5.004_04이며 udunits-1.11.6에서 추전하는 것은 5.003 이상 버전이다. (<http://www.metronet.com/perlinfo/perl5.htm>)

%./configure --prefix=/usr/local/unidata/udunits

%make all

%make test

%make install

%make clean

  

\#udunits
