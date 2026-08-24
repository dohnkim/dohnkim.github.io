---
title: "CM2.1 모의 (case: CM2.1p1)"
author: 김동훈
date: 2009-12-29T17:29:07+09:00
tags: [수치모델, 접합모델]
slug: "CM21-모의-case-CM21p1"
aliases: ["/261/", "/entry/CM21-모의-case-CM21p1/"]
draft: true
tistory_id: 261
---

[컴파일]  
입력화일 중에 *.res 가 바이너리 화일이므로  
옵션에 byteswapio 를 추가해서 컴파일 한다.  
  
[CPU 갯수 바꾸기]  
  - run.csh 의 npes 의 갯수를 수정  
  - input.nml의 ocean_npes 와 atmos_npes의 갯수를 수정하고  
fv_core_nml의 layout과 ocean_model_nml의 layout을 적절하게 수정한다.
