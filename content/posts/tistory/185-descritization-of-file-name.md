---
title: "descritization of file name"
author: 김동훈
date: 2005-03-17T18:21:00+09:00
tags: [프로그래밍]
slug: "descritization-of-file-name"
aliases: ["/185/", "/entry/descritization-of-file-name/"]
draft: true
tistory_id: 185
---

\#!/bin/csh -f  
  
set file_name = /home/dhkim/test.nc  
set header = $file_name:h  
set fname = $file_name:t  
set ext = $file_name:e
