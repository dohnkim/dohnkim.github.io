---
title: 해양 관측자료 및 수치모델 예측자료의 활용과 분석
description: "원시방정식에서 출발해 해양·기상 변수의 종류, 관측 기기, 자료 서비스, 자료를 그림으로 표출하는 방법까지 한 번에 훑는 개론."
summary: "원시방정식에서 출발해 해양·기상 변수의 종류, 관측 기기, 자료 서비스, 자료를 그림으로 표출하는 방법까지 한 번에 훑는 개론."
author: 김동훈
tags: [수치모델, 자료형식, 시각화]
date: 2019-01-23
slug: "MMdata"
aliases: ["/MMdata/"]
---


## 원시방정식(Primitive Equation)

대기와 해양의 유체를 기술하는데 사용되는 방정식은 다음의 세가지가 있다.

* 연속방정식(continuity equation)
* <u>운동량 보존 방정식(momentum equation)</u>
* 열에너지 방정식(thermal energy equation)

### Navier-Stokes equations

N-S 방정식은 점성을 가진 유체의 운동을 기술하는 비선형 편미분 방정식이다.<br>이 방정식은 대기와 해양의 분석과 예측 등을 연구하는데 사용되고 있다.<br>N-S 방정식은 여러가지 형태로 쓰이지만, [아인슈타인 표기법](https://ko.wikipedia.org/wiki/%EC%95%84%EC%9D%B8%EC%8A%88%ED%83%80%EC%9D%B8_%ED%91%9C%EA%B8%B0%EB%B2%95)을 사용하면 다음과 같다.

![N-S_M](/images/MMdata/N-S_M.png)

### The Primitive Equations in Cartesian Coordinates

* momentum equations<br>

  ![momentum eqs.](/images/MMdata/momentum_eqs.png)

* continuity equation<br>![continuity eq.](/images/MMdata/continuity_eq.png)

* temperature equation<br>![temperature eq.](/images/MMdata/temperature_eq.png)

* salinity equation<br>![salinity eq.](/images/MMdata/salinity_eq.png)

* density equation<br>![density eq.](/images/MMdata/density_eq.png)

---

## 해양-기상 변수의 종류

해양과 기상 분야에서 사용되는 변수들은 scalar 자료와 vetor 자료로 구분할 수 있다.

* 지형자료 : 수심, 표고

  * ETOPO2: Topography and Bathymetry<br>![etopo_global](/images/MMdata/etopo_global.png)![etopo_sphere](/images/MMdata/etopo_sphere.png)<br>(1995년 작품, 김동훈)

* Scalar :<br>기온(Temperature, \(^oC\)),<br>기압(Pressure, \(hPa\)),<br>습도(Humidity, relative, \(\%\)),<br>강수량(\(mm\)),<br>수온(\(^oC\)),<br>염분(\(o/_{oo},\  g/kg\)), 등...

  * 수온(Ocean Temperature, Sea Temperature, Water Temperature)<br>

    <iframe src="https://youtube.com/embed/4d8TZDzNUmA/18.jpg" frameborder="1" allow="autoplay; encrypted-media" allowfullscreen></iframe>

    (2003년 작품: 김동훈)

  * 해수면 높이 (SSH, Sea Surface Height)<br>

    <iframe src="https://youtube.com/embed/TsJYgdqJD-E?t=12" frameborder="1" allow="autoplay; encrypted-media" allowfullscreen></iframe>

    (1996년 작품)

* Vector :<br>바람(Wind, \(m/s\)),<br>유속(Currents, \(m/s\)), 등 ...

  * 해수면 유속(Sea Surface Currents)<br>[![OGCM](/images/MMdata/OGCM.png)](/images/MMdata/OGCM.png)<br>(2003년 작품: 김동훈)

* Flux(속) :<br>열속(heat flux),<br>담수속(fresh water flux)<br>[![flux](/images/MMdata/flux.png)](https://slideplayer.com/slide/9244130/)
  * 열속(heat flux) : <br>![image-20190123145851303](/images/MMdata/HeatFlux.png)
  * 담수속(fresh water flux) :<br>Evapolation - Pricipitation<br>[![E-P](/images/MMdata/e-p.gif)](https://www.jeju.go.kr/files/editor/e26d259b-8289-4dd8-99f7-6bca92189e3a.gif)

---

## [해양-기상 자료 형태(형식, format)의 종류](/DataFormat/)

* text(ascii)
* binary
* bin + ctl
* grib & grib2
* hdf(4,5)
* NetCDF
* ... ...

---

## 해양-기상 관측 기기들

* Remote Sensing
  * 인공위성
  * 레이더
  * 라이더
* Direct Sensing
  * 부이(Buoy) 
  * 프로파일러 : ADCP, CTD
  * 자동관측기기 : AWS

---

## 해양-기상 자료들

* [Argo](http://www.argo.ucsd.edu/)
* [GTSPP](http://www.nodc.noaa.gov/GTSPP/)
* [CCHDO](http://whpo.ucsd.edu/)
* [World Ocean Database](http://www.nodc.noaa.gov/OC5/WOD/pr_wod.html)
* [World Ocean Atlas](http://www.nodc.noaa.gov/OC5/WOA09/pr_woa09.html)<br>: Monthly, seasonal and annual hydrographic data from the U.S.
  * 2001, 2005, 2009, 2013
* [World Ocean Circulation Experiment(WOCE)](https://www.nodc.noaa.gov/woce/)<br>: Global \(0.5^o \times 0.5^o\) gridded climatology
* [SeaDataNet](http://www.seadatanet.org/Data-Access/Common-Data-Index-CDI)
* [Medar/Medatlas](http://www.ifremer.fr/medar/)

---

## 해양-기상 자료 서비스

* PODAAC

  (Physical Oceanography Distributed Active Archive Center)

  [![podaac](/images/MMdata/podaac.png)](https://podaac.jpl.nasa.gov/)

---

## [해양-대기 자료의 처리 및 표출](/JuNo/)

* scalar

  * Contour

    중첩일기도 (고층일기도+적외영상)

    ![contour_kma](/images/MMdata/contour_kma.png) 정지화면상에서 여러가지 성분을 함께 나타내기 좋음.

  * Color : ![image-20190123190643492](/images/MMdata/color_ts.png)

  * Surface

    ![surface-01](/images/MMdata/surface-01.png) ![surface-02](/images/MMdata/surface-02.png) ![surface-03](/images/MMdata/surface-03.png) ![surface-04](/images/MMdata/surface-04.png)

* vector

  * Arrow : ![arrow_es](/images/MMdata/arrow_es.png)

  * Tracer : ![tracer_es](/images/MMdata/tracer_es.png)

  * Streamline

    벡터성분의 움직임을 표현하기 좋지만 난이도 높음.

    * OpenDX : ![opendx](/images/MMdata/opendx.png)
    * Maya : ![maya](/images/MMdata/maya.png)

* Virtual Reality (Strereo Graphic)

  * Maya, NCSA

    ![vr_maya](/images/MMdata/vr_maya.png) NCAS에서 제작한 예로써 realtime rendering은 아님.

---

<center>- END -</center>

---

<br><br>

<br>

