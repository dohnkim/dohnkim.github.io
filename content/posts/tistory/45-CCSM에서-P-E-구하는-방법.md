---
title: "CCSM에서 P-E 구하는 방법"
author: 김동훈
date: 2006-04-17T23:36:44+09:00
tags: [자료분석, 접합모델]
slug: "CCSM에서-P-E-구하는-방법"
aliases: ["/45/", "/entry/CCSM에서-P-E-구하는-방법/"]
draft: true
tistory_id: 45
---

CCSM의 대기모형 결과 내에는  
증발량에 관련된  
QFLX(Surface water flux, kg/m^2/s) 와  
강수량인  
PRECC(Convective precipitation rate, m/s),  
PRECL(Large-scale (stable) precipitation rate, m/s) 가 있다.  
  
우선 증발량은 다음과 같이 구한다.  
E(mm/day) = QFLX * 86400.0(1/sec) * 1000.0(mm) / 1000.0(kg/m^3)  
  
강수량은 다음과 같이 구한다.  
P(mm/day) = (PRECC+PRECL)*86400(1/sec)*1000.0(mm)  
  
이렇게 구한 결과에서 P - E 를 계산하면 된다.
  

\#접합모형 #CCSM #P-E
