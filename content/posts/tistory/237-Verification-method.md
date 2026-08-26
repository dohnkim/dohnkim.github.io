---
title: "Verification method"
description: "예측 성능을 검증할 때 쓰는 지표들. MERR, RMSE 등의 정의와 수식."
summary: "예측 성능을 검증할 때 쓰는 지표들. MERR, RMSE 등의 정의와 수식."
author: 김동훈
date: 2007-12-13T19:54:35+09:00
tags: [자료분석]
slug: "Verification-method"
aliases: ["/237/", "/entry/Verification-method/"]
tistory_id: 237
---

- Quantitative analysis -

- **MERR** (Mean Error) : What is the average forecast error ?  
  MERR (`-oo~oo`) = `1/n sum_(i=1)^n (F_i - O_i )`
- **RMSE** (Root Mean Square Error) : What is the average magnitude of the forecast errors?  
  RMSE (`0~oo`) = $sqrt((1)/(n)sum_(i=1)^(n)(F_i-O_i)^2)$
- **CORR** (Correlation Coefficient) : How well did the forecast values correspond to the observed values ?  
  CORR (`-1~1`) = `( sum (F - bar F )( O - bar O )) / ( sqrt( sum (F - bar F )^2 ) sqrt( sum (O - bar O )^2 ) )`

![](/images/tistory/237/fk020000000001.JPG)
