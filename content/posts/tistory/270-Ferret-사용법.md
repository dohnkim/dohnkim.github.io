---
title: "Ferret 사용법"
description: "해양수치모델러를 위한 Ferret 사용법. tripolar 격자를 그리는 법 등 실제로 필요한 것들만."
summary: "해양수치모델러를 위한 Ferret 사용법. tripolar 격자를 그리는 법 등 실제로 필요한 것들만."
author: 김동훈
date: 2012-04-29T11:18:07+09:00
tags: [시각화]
slug: "Ferret-사용법"
aliases: ["/270/", "/entry/Ferret-사용법/"]
tistory_id: 270
---

1. 여기에서는 Ferret v6.x를 기반으로 해양수치모델러들이 필요한 각종 유용한 사용법을 설명한다.

2. tripolar 격자 그리는 법

- 일반적으로 다음과 같이 그리면 된다.  
  shade temp,geolon_T,geolat_T
- 극지역은 다음과 같이 그린다.  
  set region/y=60.01n:89.99n  
  let x_t = geolon_t[d=2]  
  let y_t = geolat_t[d=2]  
  let xv_t = geolon_t[d=2]  
  let yv_t = geolat_t[d=2]  
    
  let maskA=sst[d=3]/sst[d=3]  
  let mask2=missing(maskA,-1000)  
    
  def grid/x=area_t[d=2]/y=area_t[d=2] g_t  
  go mp_stereographic_north 350  
  let mp_lambda = xv_t * deg2rad  
  let mp_phi = yv_t * deg2rad  
  set grid g_t  
    
  go mp_aspect  
  shade/nokey/nolab/lev=(-1000 0 1000)/pal=gray mask2, x_page, y_page  
  shade/nolab/line/key/y=50:90/lev=(0,4,0.2)(inf)/over cm3, x_page, y_page  
  fill/over/nolab/line/key/y=50:90/lev=(0,4,0.2)(inf) cm3, x_page, y_page
