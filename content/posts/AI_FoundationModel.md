---
title: "대기·해양 AI 파운데이션 모델은 무엇을 갖추어야 하는가"
description: "AI 기상예측이 수치예보를 따라잡은 지금, 대기·해양 '파운데이션 모델'이라는 이름에 걸맞으려면 무엇을 갖추어야 하는지를 네 개의 대주제와 16개 요건으로 정리한 해설. 2026년 대기(Atmosphere)에 실린 논문 전문입니다."
summary: "AI 기상예측이 수치예보를 따라잡은 지금, 대기·해양 '파운데이션 모델'이라는 이름에 걸맞으려면 무엇을 갖추어야 하는지를 네 개의 대주제와 16개 요건으로 정리한 해설. 2026년 대기(Atmosphere)에 실린 논문 전문입니다."
author: 김동훈, 문일주, 임서현
tags: [딥러닝, 수치예보, 기상해양]
date: 2026-11-30
slug: "AI_FoundationModel"
---

What Defines an Atmosphere-Ocean AI Foundation Model? Requirements and Design Principles

김동훈<sup>1)</sup>, 문일주<sup>1),2)\*</sup>, 임서현<sup>2)</sup>
(Dong-Hoon Kim, Il-Ju Moon, Seo-Hyeon Im)

<sup>1)</sup> 국립제주대학교 태풍연구센터<br>
<sup>2)</sup> 한국태풍연구소<br>
\* 교신저자: 문일주, ijmoon@jejunu.ac.kr

> 아래는 다음 논문의 전문입니다.
>
> **김동훈**, 문일주, 임서현, 2026: 대기·해양 AI 파운데이션 모델은 무엇을 갖추어야 하는가.
> *대기(Atmosphere)*, **36**(4), 393–414.
> [doi:10.14191/Atmos.2026.36.4.393](https://doi.org/10.14191/Atmos.2026.36.4.393)
>
> 2026년 7월 30일 접수 · 2026년 8월 26일 수정 · 2026년 9월 25일 게재 확정 · 2026년 11월 30일 출판.
> Copyright Ⓒ 2026 한국기상학회. 저자 본인의 논문을 출처를 밝히고 원문 그대로 옮겼습니다.

## Abstract

Data-driven artificial intelligence (AI) models have rapidly approached, and in many cases surpassed, traditional numerical weather prediction for global medium-range forecasting. The field is now moving from task-specific models toward general-purpose “foundation models” for the Earth system. However, the term <em>foundation model</em> is being applied to systems of widely differing capability, from atmospheric forecasters trained on a single reanalysis to coupled Earth-system models, without an agreed definition. This ambiguity complicates fair comparison, obscures dataset-induced biases, and hinders assessment of operational trustworthiness. This review argues that the definition of an atmosphere-ocean AI foundation model should be expressed as a concrete set of requirements rather than an abstract label. Synthesizing recent progress and limitations, we organize these requirements into four themes. The first, architecture and dynamics, covers flexible spatial and temporal representations, two-way atmosphere-land-ocean-sea-ice coupling, and physical consistency. The second, data and prediction, encompasses heterogeneous-data learning, AI-based data assimilation and initial-state generation, probabilistic prediction, and extension across forecast horizons. The third, scalability and application, spans multi-scale global-to-local prediction, parameter-efficient fine-tuning, and the representation of extremes and tail risk. The fourth, reliability and operations, addresses long-term stability, benchmark standardization, interpretability, computational operability, and data governance. We further show that these requirements are mutually dependent and vary in maturity, and that tropical cyclone structure prediction and air-sea feedback, where coupling, high resolution, and tail risk intersect, remain a demanding frontier, even though recent cyclone-specific models have reduced intensity errors in operational verification. We conclude by outlining the path toward an Earth-system digital twin.

**Key words**: Atmosphere-ocean AI foundation model, Machine-learning weather prediction, Atmosphere-land-ocean-sea ice coupling, AI-based data assimilation, Earth-system digital twin

## 1. 서론

### 1.1 인공지능 기상예측의 부상

지난 수년간 자료 기반(data-driven) 인공지능(artificial intelligence, AI) 기상예측 모델은 전지구 중기예보에서 전통적 수치예보(numerical weather prediction, NWP)에 필적하거나 이를 능가하는 성능을 빠르게 보여 왔다(Kim et al., 2025). GraphCast는 0.25° 전지구 해상도에서 10일 예측을 1분 이내에 산출하면서, 다수의 검증 변수에서 유럽중기예보센터(ECMWF)의 고해상도 결정론 예보(HRES)보다 우수한 결과를 보고하였다(Lam et al., 2023). Pangu-Weather는 3차원 지구 특화 트랜스포머(3D Earth-specific Transformer)를 이용하여 결정론 중기예보에서 IFS 대비 의미 있는 예측시간 이득을 보고하였고(Bi et al., 2023), FuXi는 계단식(cascade) 구조를 통해 15일까지 예측 성능을 확장하였다(Chen et al., 2023a). 확률예보 영역에서는 확산모형(diffusion model) 기반의 GenCast가 ECMWF 앙상블(ENS) 대비 다수의 검증 목표에서 우수한 중기 확률예보 성능을 보고하였다(Price et al., 2025). 운영 측면에서도 변화가 나타나, ECMWF는 2025년에 AI 기반 통합예보시스템(AIFS)을 운영예보에 도입하고 이어 앙상블 버전까지 운영화하였다(Lang et al., 2024; ECMWF, 2025a, 2025b).

이러한 흐름은 단일 과제에 특화된 예보모델을 넘어, 다양한 변수·해상도·예측기간·지구시스템 성분을 하나의 대규모 모델로 다루려는 시도로 확장되고 있다. ClimaX는 서로 다른 변수와 시공간 범위를 가진 이종(heterogeneous) 기후·기상 자료를 학습하여 다양한 하류 과제로 미세조정(fine-tuning)할 수 있는 구조를 제시하였고(Nguyen et al., 2023), Aurora는 대규모 지구시스템 자료로 사전학습한 뒤 고해상도 기상, 대기질, 해양 파랑, 태풍 진로 등 여러 과제로 확장 가능함을 보였다(Bodnar et al., 2025). 나아가 Aardvark Weather는 재분석이나 분석장에 의존하지 않고 관측자료를 직접 입력하여 예측을 산출하는 종단간(end-to-end) 자료 기반 예측 가능성을 제시하였다(Allen et al., 2025). 한편 자료 기반 학습에 물리 법칙을 직접 결합하려는 흐름도 함께 발전하여, 물리정보 신경망(physics-informed neural networks, PINNs)과 연산자 학습(operator learning, OL)은 자료가 희소하거나 잡음이 큰 조건에서도 물리적으로 일관된 예측을 가능하게 하는 대안적 학습 패러다임으로 제시되고 있다(Kim and Moon, 2025). 이처럼 최근 연구의 방향은 “특정 예보모델”에서 “지구시스템 전반에 적용 가능한 범용 모델”, 즉 파운데이션 모델(foundation model)로 이동하고 있다.[^1]

### 1.2 파운데이션 모델 정의의 모호성

파운데이션 모델이라는 용어는 본래 대규모 자료로 사전학습하여 다양한 하류 과제에 맞게 조정할 수 있는 모델을 가리키며, 자연어처리와 컴퓨터비전 분야에서 그 개념과 평가 관행이 비교적 명확하게 정립되어 왔다(Bommasani et al., 2021). 그러나 대기·해양 분야에서는 이 용어가 빠르게 확산되는 과정에서, 무엇을 대기·해양 파운데이션 모델로 볼 것인가에 대한 합의가 충분히 정립되지 않은 채 사용되고 있다. 동일한 명칭이 1) 단일 재분석 자료로 학습한 고성능 중기 대기예보모델, 2) 여러 변수와 과제로 미세조정 가능한 사전학습 모델, 3) 대기·해양·해빙·파랑을 함께 다루는 결합 지구시스템 모델 등 서로 다른 수준의 모델에 혼용되고 있는 것이다.

이러한 모호성은 단순한 용어 문제가 아니라 평가와 신뢰의 문제로 이어진다. 어떤 모델을 “파운데이션 모델”이라고 부를 때, 그것이 갖추어야 할 최소 요건이 무엇인지 명확하지 않으면, 모델 간 공정한 비교가 어렵고, 특정 자료원의 편향이 모델의 일반성으로 오인될 수 있으며, 현업 적용에 필요한 신뢰성·재현성·운영성을 판단하기 어렵다. 따라서 대기·해양 파운데이션 모델의 개념을 정의하는 일이 중요한 시점에 도달하였으며, 그 정의는 추상적 선언이 아니라 모델이 충족해야 할 구체적 요건의 형태로 제시될 필요가 있다.

본 논문은 새로운 모델을 구축하고 검증하는 것을 목표로 하지 않는다. 대신, 현재까지의 연구 흐름과 한계를 종합하여, 대기·해양 파운데이션 모델이 갖추어야 할 요건을 체계적으로 정리하고 설계 원칙을 제언하는 것을 목적으로 한다. 이는 성격상 요건 정의 중심의 종합·전망(review/position) 논문에 해당한다.

본 논문이 다루는 요건은 공간과 시간의 표현, 이종 지구시스템 자료 학습, 대기(-지면)-해양(-해빙) 결합, AI 기반 자료동화와 초기화, 결정론·확률론적 예측, 다중 시간규모 예측성, 전지구-지역-국지 다중해상도 확장, 파라미터 효율적 미세조정, 물리 제약과 보존성, 장기 안정성과 기후 표류(climate drift) 제어, 표준화된 평가체계, 극한현상과 극단 위험(tail risk), 해석가능성과 물리 진단, 현업 운영성, 자료 관리 체계(data governance)와 재현성을 포괄한다. 이 요건들을 평면적으로 나열하면 논의가 산만해지므로, 본 논문은 이를 네 개의 대주제로 묶어 제시한다(Fig. 1).

<figure id="F1" class="paper-figure">
<img src="/images/AI_FoundationModel/fig01.webp" alt="Fig. 1." loading="lazy">
<figcaption><strong>Fig. 1.</strong> Four requirement themes for an atmosphere-ocean AI foundation model. (Theme 1) Architecture and dynamics: heterogeneous native grids (latitude-longitude, HEALPix, ocean grids, and icosahedral meshes) are unified into a common latent representation, and a prediction core couples the atmosphere, ocean, sea ice, and waves. (Theme 2) Data and prediction: AI-based data assimilation integrates diverse observations into an initial state, and forecasts are generated as probabilistic ensembles. (Theme 3) Scalability and application: regional high-resolution refinement and multi-task outputs, including tropical cyclone, ocean-wave, and global prediction. (Theme 4) Reliability, operations, and governance: long-term stability and climate-drift control, benchmark standardization, interpretability and physical diagnostics, operational readiness (MLOps), and data governance and reproducibility (FAIR).</figcaption>
</figure>

- 제1주제: 아키텍처 및 동역학 설계 — 공간과 시간 표현, 대기(-지면)-해양(-해빙) 결합, 물리 제약과 보존성 (제2장)

- 제2주제: 자료 처리 및 예측 패러다임 — 이종 지구시스템 자료 학습, AI 기반 자료동화와 초기화, 결정론·확률론적 예측, 다중 시간규모 예측성 (제3장)

- 제3주제: 확장성 및 응용 — 전지구-지역-국지 다중해상도 확장, 파라미터 효율적 미세조정, 극한현상과 극단 위험 (제4장)

- 제4주제: 신뢰성, 운영, 자료 관리 — 장기 안정성과 기후 표류 제어, 표준화된 평가체계, 해석가능성과 물리 진단, 현업 운영성, 자료 관리 체계와 재현성 (제5장)

본 논문의 기여는 다음과 같다. 흩어져 논의되던 다수의 요건을 네 개의 대주제로 구조화하여 대기·해양 파운데이션 모델의 정의를 요건의 집합으로 구체화한다. 각 요건에 대해 현재 모델들이 도달한 수준과 남은 과제를 구분하여, 이미 성숙한 영역과 미개척 영역을 식별한다. 특히 대기-해양 결합과 태풍 내부 구조·해양 되먹임 예측처럼 사회적 수요가 크지만 현재 AI 모델이 취약한 영역을 향후 연구의 핵심 방향으로 제시한다.

본 논문의 구성은 다음과 같다. 제1장 서론에 이어, 제2장에서는 모델의 아키텍처와 동역학 설계 요건을, 제3장에서는 자료와 예측 패러다임 요건을, 제4장에서는 확장성과 응용 요건을, 제5장에서는 신뢰성·운영·자료 관리 요건을 다룬다. 제6장 토론에서는 요건 간 상호 의존성과 성숙도를 종합하고, 지구시스템 디지털 트윈으로의 확장 가능성과 한계를 논의한 뒤 결론을 맺는다.

### 1.3 주요 인공지능 대기·해양 모델 개관

이후 장에서는 동일한 모델을 여러 요건의 맥락에서 반복적으로 언급하게 되므로, 혼선을 줄이기 위해 본 절에서 주요 모델을 유형별로 한 번에 정리한다(Table 1). 이후 본문에서는 각 모델을 필요한 요건 맥락에서 참조만 한다.

<figure id="T1" class="paper-table">
<figcaption><strong>Table 1.</strong> Overview of major AI-based atmosphere-ocean models by category. For each model, the representative data source, spatial grid, temporal treatment, probabilistic capability, and coupling scope are compared.</figcaption>
<div class="paper-table__scroll"><table>
<thead><tr><th>Model</th><th>Category</th><th>Representative data source</th><th>Spatial grid</th><th>Temporal treatment</th><th>Probabilistic forecast</th><th>Coupling scope</th><th>Reference</th></tr></thead>
<tbody>
<tr><td>GraphCast</td><td>Deterministic atmospheric, medium-range</td><td>ERA5</td><td>0.25° lat-lon (internal icosahedral)</td><td>6-hourly autoregressive</td><td>Deterministic</td><td>Atmosphere-focused (SST as boundary)</td><td>Lam et al., 2023</td></tr>
<tr><td>Pangu-Weather</td><td>Deterministic atmospheric, medium-range</td><td>ERA5</td><td>0.25° lat-lon</td><td>Separate model per lead time</td><td>Deterministic</td><td>Atmosphere-focused</td><td>Bi et al., 2023</td></tr>
<tr><td>FuXi</td><td>Deterministic atmospheric, medium-range</td><td>ERA5</td><td>0.25° lat-lon</td><td>6-hourly cascade</td><td>Deterministic</td><td>Atmosphere-focused</td><td>Chen et al., 2023a</td></tr>
<tr><td>FengWu</td><td>Deterministic atmospheric, medium-range</td><td>ERA5</td><td>0.25° lat-lon</td><td>6-hourly autoregressive</td><td>Deterministic</td><td>Atmosphere-focused</td><td>Chen et al., 2023b</td></tr>
<tr><td>FourCastNet</td><td>Deterministic atmospheric (operator-based)</td><td>ERA5</td><td>0.25° lat-lon</td><td>Autoregressive</td><td>Deterministic (perturbable)</td><td>Atmosphere-focused</td><td>Pathak et al., 2022</td></tr>
<tr><td>GenCast</td><td>Probabilistic atmospheric, medium-range</td><td>ERA5</td><td>0.25° lat-lon</td><td>Diffusion-based generation</td><td>Probabilistic (ensemble)</td><td>Atmosphere-focused</td><td>Price et al., 2025</td></tr>
<tr><td>AIFS / AIFS-ENS</td><td>Operational deterministic and probabilistic</td><td>ECMWF analyses</td><td>Graph-based</td><td>6-hourly</td><td>Deterministic + ensemble</td><td>Atmosphere-focused (surface-ocean extension under way)</td><td>Lang et al., 2024</td></tr>
<tr><td>NeuralGCM</td><td>Hybrid physics-AI</td><td>ERA5</td><td>Spherical-harmonic grid</td><td>Differentiable time integration</td><td>Deterministic + ensemble</td><td>Atmospheric GCM (prescribed ocean)</td><td>Kochkov et al., 2024</td></tr>
<tr><td>ClimaX</td><td>Foundation (climate)</td><td>CMIP6 and others</td><td>Lat-lon tokens</td><td>Task-dependent</td><td>Task-dependent</td><td>Atmosphere and climate</td><td>Nguyen et al., 2023</td></tr>
<tr><td>Aurora</td><td>Foundation (Earth system)</td><td>Multi-source Earth system data</td><td>Patch-based</td><td>Autoregressive</td><td>Task-dependent</td><td>Atmospheric with extensions (e.g., waves)</td><td>Bodnar et al., 2025</td></tr>
<tr><td>Prithvi WxC</td><td>Foundation (weather and climate)</td><td>MERRA-2</td><td>Lat-lon tokens</td><td>Rollout</td><td>Task-dependent</td><td>Atmosphere-focused</td><td>Schmude et al., 2024</td></tr>
<tr><td>Aardvark Weather</td><td>End-to-end, observation-based</td><td>Observations (pretrained on reanalysis, fine-tuned on observations)</td><td>Observations → gridded initial state → station outputs</td><td>Autoregressive</td><td>Deterministic</td><td>Atmosphere-focused</td><td>Allen et al., 2025</td></tr>
<tr><td>DLESyM</td><td>Coupled Earth system (long-range)</td><td>Reanalysis</td><td>HEALPix and others</td><td>Multi-rate atmosphere/ocean</td><td>Deterministic</td><td>Atmosphere-ocean coupled</td><td>Cresswell-Clay et al., 2025</td></tr>
<tr><td>XiHe</td><td>Ocean-only forecasting</td><td>GLORYS12 ocean reanalysis + ERA5</td><td>1/12° global ocean grid</td><td>Daily autoregressive, by lead time</td><td>Deterministic</td><td>Ocean-only (atmospheric forcing as input)</td><td>Wang et al., 2024</td></tr>
<tr><td>WenHai</td><td>Ocean-only forecasting</td><td>GLORYS12 ocean reanalysis + ERA5</td><td>1/12° eddy-resolving</td><td>Daily autoregressive</td><td>Deterministic</td><td>Ocean-only (atmospheric forcing as input)</td><td>Cui et al., 2025</td></tr>
<tr><td>LangYa</td><td>Ocean-only forecasting</td><td>GLORYS12 ocean reanalysis + ERA5</td><td>1/12° global ocean grid</td><td>Non-autoregressive, direct 1&#126;7 day forecast</td><td>Deterministic</td><td>Ocean-only (atmospheric forcing as input)</td><td>Yang et al., 2024</td></tr>
<tr><td>ORCA-DL</td><td>Ocean dynamics (seasonal-decadal)</td><td>CMIP6 models (20)</td><td>1° global three-dimensional ocean grid</td><td>Monthly long-term integration</td><td>Ensemble (10 members)</td><td>Ocean-focused (wind-stress atmospheric forcing)</td><td>Guo et al., 2025</td></tr>
<tr><td>GraphDOP</td><td>AI data assimilation, end-to-end (observation-based)</td><td>Observations only for training and initialisation (reanalysis used for verification only)</td><td>Dynamic graph of irregular observations; latent dynamics in observation space</td><td>12-hourly observation-based autoregressive</td><td>Deterministic</td><td>Atmosphere-focused</td><td>Alexe et al., 2024</td></tr>
<tr><td>FengWu-4DVar</td><td>AI forecast-4D-Var coupled data assimilation</td><td>Observations + AI forecast background</td><td>1.4° lat-lon</td><td>Assimilation-forecast cycling</td><td>Deterministic</td><td>Atmosphere-focused</td><td>Xiao et al., 2024</td></tr>
</tbody>
</table></div>
</figure>

대기 중심 결정론 중기예보 계열로는 GraphCast(Lam et al., 2023), Pangu-Weather(Bi et al., 2023), FuXi(Chen et al., 2023a), FengWu(Chen et al., 2023b), 그리고 스펙트럼 연산자(spectral operator) 기반의 FourCastNet(Pathak et al., 2022)이 대표적이다. 이들은 대체로 ERA5 재분석 자료(Hersbach et al., 2020)를 학습하여 0.25° 전지구 격자에서 6시간 간격 자기회귀(autoregressive) 예측을 수행한다. 확률예보 계열로는 확산모형 기반 GenCast(Price et al., 2025)와 ECMWF의 운영형 AIFS 및 그 앙상블(Lang et al., 2024)이 있다. 물리-AI 혼합(hybrid) 계열로는 물리 기반 역학코어와 기계학습 모수화를 결합한 NeuralGCM(Kochkov et al., 2024)이 대표적이며, 장기 안정성과 기후모의 가능성을 보였다.

파운데이션 모델로 명시적으로 제시된 계열로는 CMIP6 기반 사전학습을 활용한 ClimaX(Nguyen et al., 2023), 대규모 이종 지구시스템 자료로 사전학습한 Aurora(Bodnar et al., 2025), 그리고 MERRA-2 자료 기반의 대형 모델인 Prithvi WxC(Schmude et al., 2024)가 있다. 종단간·관측 기반 계열로는 관측에서 직접 예보를 산출하는 Aardvark Weather(Allen et al., 2025)가 있다.

한편 제목이 시사하는 “대기·해양”의 관점에서 보면, 위 모델들은 대부분 대기 중심이며 해양 성분의 비중이 작다. 최근에는 전용 해양 AI 모델과 결합 지구시스템 AI 모델이 등장하기 시작하였다. 전자에는 XiHe(Wang et al., 2024), WenHai(Cui et al., 2025), LangYa(Yang et al., 2024) 등 이른바 1세대 전지구 해양 예측 모델이 포함되며, 후자에는 대기-해양 결합 장기 적분을 시도한 DLESyM(Cresswell-Clay et al., 2025)과 계절-십년 규모 해양 역학 예측을 목표로 한 ORCA-DL(Guo et al., 2025) 등이 있다. 또한 AI 기반 자료동화(AI-DA) 계열로는 관측에서 직접 초기장을 생성하려는 GraphDOP(Alexe et al., 2024), 기존 4차원 변분동화와 AI 예보를 결합한 FengWu-4DVar(Xiao et al., 2024) 등이 보고되었다.

이상의 개관은 이후 장에서 제시할 요건이 어디에서 도출되었는지를 함께 보여 준다. 즉 1) 대부분의 모델이 ERA5의 위경도 격자와 6시간 고정 간격에 묶여 있다는 점은 유연한 공간·시간 표현 요건의 근거가 되고, 2) 해수면온도와 해빙을 외부 경계조건으로만 사용한다는 점은 양방향 결합 요건의 근거가 되며, 3) 실시간 예측이 여전히 물리 기반 자료동화가 산출한 분석장에 의존한다는 점은 이종 자료 학습과 AI 자료동화 요건의 근거가 된다. 또한 4) 기록 경신 수준의 극한 사건에서 수치모델 대비 열위가 보고된 점은 확률예측과 극단 위험 요건으로, 5) 장기 적분에서의 보존 위반과 기후 표류가 보고된 점은 물리 일관성과 장기 안정성 요건으로 이어진다.

## 2. 아키텍처 및 동역학 설계 요건

본 장은 파운데이션 모델의 “뼈대”에 해당하는 요건, 즉 공간을 어떻게 표현할 것인가(2.1), 시간을 어떻게 표현할 것인가(2.2), 대기와 해양을 어떻게 결합할 것인가(2.3), 그리고 그 위에서 물리 법칙과의 일관성을 어떻게 확보할 것인가(2.4)를 다룬다. 이 네 요건은 독립적이지 않다. 공간·시간 표현은 결합 구조의 전제가 되고, 물리 일관성은 이 모든 표현이 장기적으로 붕괴하지 않도록 묶어 주는 제약으로 작용한다.

### 2.1 유연한 공간 표현

대부분의 기존 AI 기상모델은 정규 위경도(latitude-longitude) 격자에서 학습되는데, 이는 ERA5와 같은 주요 재분석 자료가 해당 격자로 제공되기 때문이다(Hersbach et al., 2020). 이 선택은 자료 처리와 벤치마크 재현을 단순하게 만들지만, 구면(sphere)을 직사각형 격자로 표현하는 데서 비롯되는 기하학적 왜곡을 수반한다. 고위도로 갈수록 격자 면적이 작아지고 극지방에서 해상도가 과도하게 집중되며, 면적 가중(area weighting), 스펙트럼 표현, 극지 에너지·질량 보존, 해빙 예측, 대기-해양 결합에서 불리하게 작용할 수 있다.

이러한 한계를 줄이기 위한 대안으로는 모든 셀이 동일 면적을 갖는 HEALPix 격자(Górski et al., 2005; Karlbauer et al., 2024), 정이십면체 기반의 다중해상도 격자망(icosahedral mesh), 전지구 폐곡면을 유지하면서 특정 영역에 해상도를 집중할 수 있는 신축 육면체구 격자망(stretched cubed-sphere mesh), 그리고 관측점·격자점을 절점(node)과 연결선(edge)으로 표현하는 그래프 격자망(graph mesh) 등이 있다. 이때 본 논문은 격자(grid)와 격자망(mesh)을 구분하여 사용한다. 격자는 자료가 저장·제공되는 규칙적 배열을, 격자망은 모델 내부 연산을 위해 구면을 절점과 연결선으로 이산화한 구조를 가리키며, 전자는 주로 입출력 자료의 형식을, 후자는 주로 모델의 내부 표현을 규정한다. GraphCast가 입출력은 위경도 격자를 쓰되 내부 연산을 다중규모 정이십면체 격자망 기반 그래프 신경망으로 수행한 것은(Lam et al., 2023), 입력 격자에 종속되지 않는 잠재 표현(latent representation), 즉 모델 내부에서 물리 변수를 압축해 담아 두는 중간 표현의 유용성을 보여 준 사례로 볼 수 있다. AIFS 역시 그래프 기반 인코더·디코더(encoder-decoder)와 트랜스포머 처리부를 결합한 유연한 구조를 채택하였다(Lang et al., 2024).

문헌이 시사하는 바를 종합하면, 위경도 격자는 초기 개발과 비교에는 유리하지만 파운데이션 모델의 최종 형태로는 한계가 있으며, HEALPix와 같은 등면적 구면 격자가 전지구 모델의 후보 중 하나가 될 수 있다. 다만 등면적 격자 하나만으로 모든 문제가 해결되지는 않는다. 실제 해양 자료는 삼극 격자(tripolar grid), 곡선좌표 격자(curvilinear grid) 등 다양한 격자를 사용하고, 대기와 해양은 요구되는 해상도와 경계조건이 다르기 때문이다. 따라서 본 논문은 단일 격자에 고정된 모델보다, 서로 다른 원자료 격자를 공통 잠재 구면 격자망으로 사상(mapping)하고 필요에 따라 목표 격자로 복원하는 격자에 종속되지 않는(grid-flexible) 구조가 바람직하다고 본다(Fig. 2). 이때 인코더·디코더는 단순 보간이 아니라 질량·에너지·수분 보존을 고려한 학습형 재격자화(conservative remapping)에 가깝게 설계되는 것이 좋다.

<figure id="F2" class="paper-figure">
<img src="/images/AI_FoundationModel/fig02.webp" alt="Fig. 2." loading="lazy">
<figcaption><strong>Fig. 2.</strong> Flexible spatial grid representations for atmosphere-ocean AI foundation models. (a) A regular latitude-longitude grid suffers from polar area distortion, unequal cell areas, and over-sampling near the poles. (b) An equal-area HEALPix grid provides equal-area cells, iso-latitude rings, and hierarchical subdivision. (c) An icosahedral mesh offers a multi-scale triangular graph mesh suited to latent spherical representations. (d) A variable-resolution mesh retains the closed global sphere while concentrating resolution over regions of interest. Bottom: heterogeneous native source grids (latitude-longitude atmosphere, curvilinear and tripolar ocean, and satellite/point observations) are mapped through learned conservative remapping with mass-energy-moisture consistency onto a grid-independent common latent spherical mesh representing the coupled atmosphere-ocean-wave-sea-ice state, and then decoded into task-specific output grids such as global forecast, global ocean, regional refined, and specialized grids.</figcaption>
</figure>

또한 태풍, 집중호우, 해양 전선, 연안 용승, 해빙 가장자리처럼 고해상도가 필요한 현상과 전지구 원격상관을 동시에 표현하려면, 전지구 배경장을 유지하면서 관심 영역에만 해상도를 집중하는 가변해상도 격자망(variable-resolution mesh)이 현실적이다(Nipen et al., 2026). 전지구 전체를 수 km 해상도로 학습하는 것은 계산적으로 비현실적이기 때문이다. 이 점은 다중규모 응용(제4장)과 직접 연결된다.

### 2.2 유연한 시간 표현

공간과 마찬가지로 시간 표현에서도 기존 모델 다수는 6시간이라는 고정 간격에 묶여 있다. 이는 ERA5와 기존 NWP 주기에 잘 맞아 중기예보 벤치마크에는 적합하지만(Bi et al., 2023; Lam et al., 2023), 서로 다른 시간 해상도를 갖는 대기·해양·해빙·파랑 자료를 통합하는 파운데이션 모델에는 충분하지 않다. 지구시스템은 분 단위 대류·경계층 과정부터 시간 단위 종관 변화, 일·주 단위 해양 혼합층 반응, 월·계절 단위 ENSO, 연·십년 단위 기후 변동까지 폭넓게 분리된 시간 규모를 포함한다.

시간 간격은 단순한 자료 저장 주기를 넘어, 모델이 학습해야 하는 물리 과정의 성격을 결정한다. 동일한 현재 상태에서 1시간 후와 10일 후를 예측하는 것은 사실상 서로 다른 연산자(operator)를 학습하는 문제이다. 따라서 모델은 예측 시간 간격 Δt를 명시적 입력으로 받는 것이 바람직하며, 선행시간(lead time) 임베딩, 시간해상도 토큰, 그리고 순간장·누적장·평균장을 구분하는 표시자(flag)를 함께 제공하는 시간 조건화(time conditioning)가 필요하다. 여기서 임베딩(embedding)은 선행시간과 같은 보조 정보를 신경망이 다룰 수 있는 실수 벡터로 변환하여 입력에 함께 넣는 기법을, 토큰(token)은 모델이 한 번에 처리하는 정보의 최소 단위를 뜻한다. Pangu-Weather가 1·3·6·24시간의 선행시간별 모델을 조합한 것은(Bi et al., 2023) 다중 선행시간을 다루는 한 방식이지만, 선행시간마다 별도 모델을 두는 방식은 단일한 시간 유연 모델로 보기 어렵다. 연속시간(continuous-time) 관점에서 신경 상미분방정식(Neural ODE)이나 흐름 정합(flow matching), 즉 잡음 분포에서 자료 분포로 이어지는 연속적 변환 경로를 학습하는 생성모형 기법을 이용해 임의 시간 간격 예측을 지원하려는 시도(예: ClimODE; Verma et al., 2024)는 시간적 연속성과 임의 간격 예측에 유리할 수 있으나, 대규모 운영형 전지구 결합 모델로는 아직 검증이 더 필요하다.

특히 대기-해양 결합에서는 다중 시간율(multi-rate) 결합이 중요하다. 대기는 수 시간 내에도 급변하지만 해양 내부 구조와 열용량은 일·월·계절 규모로 변하므로, 모든 성분을 단일 시간 간격으로 갱신하는 것은 비효율적이고 물리적으로도 부자연스럽다. 대기·파랑은 시간 단위로, 표층 해양과 해빙은 일 단위로, 심층 해양과 기후 기억(climate memory)은 그보다 느린 규모로 갱신하는 계층적 구조가 바람직하다(Fig. 3). 이는 전통 수치 결합모델의 결합 간격(coupling interval) 개념과 유사하나, AI 모델에서는 학습형 결합 토큰이나 교차 어텐션(cross-attention)으로 구현할 수 있다.

<figure id="F3" class="paper-figure">
<img src="/images/AI_FoundationModel/fig03.webp" alt="Fig. 3." loading="lazy">
<figcaption><strong>Fig. 3.</strong> Multi-rate atmosphere-land-ocean-sea-ice-wave coupling architecture for an atmosphere-ocean AI foundation model. The upper panel maps major Earth-system processes onto their characteristic spatial and temporal scales, from convection and turbulence on minute scales through thunderstorms and mesoscale vortices, tropical cyclones, and synoptic weather, to ocean eddies and boundary currents, sea-ice variability, the MJO and El Niño-ENSO, and climate change and ocean circulation on decadal scales; seamless AI coupling across these scales requires both vertical coupling and interactions and horizontal scale awareness and transfer. The lower panel shows a coupled Earth-system AI architecture in which the states of the atmosphere (wind, temperature), land (soil moisture), ocean (sea surface temperature, mixed layer), sea ice (concentration), and waves (wave height) are advanced together by a shared latent processor—providing cross-component interaction, Δt time conditioning, and coupling tokens—interacting with a coupling module to produce updated states of all five components.</figcaption>
</figure>

### 2.3 대기(-지면)-해양(-해빙) 결합

본 논문의 관점에서 가장 중요한 결합은 대기-해양 결합이다. 현재 다수의 AI 기상모델은 해수면온도(SST)나 해빙을 외부 경계조건 또는 보조 입력으로 사용하므로, 엄밀한 의미의 양방향 결합모델이라기보다 대기 중심 모델에 가깝다(Bi et al., 2023; Chen et al., 2023a; Lam et al., 2023). 이 구조에서는 태풍이 해양을 냉각시키고 그 냉각된 해양이 다시 태풍 강도에 영향을 주는 되먹임(feedback)을 명시적으로 표현하기 어렵다.

대기-해양 결합은 두 가지 측면에서 결정적이다. 첫째, 태풍 강도 예측이다. 태풍 강도는 SST뿐 아니라 해양 혼합층 깊이, 상층 해양열용량, 성층, 해류, 이동속도, 그리고 강한 태풍이 만드는 냉수대(cold wake)에 강하게 좌우된다. 다만 최근 태풍 특화 AI 모델은 3차원 해양 상태를 명시적으로 결합하지 않고도 강도 예측 오차를 줄였으므로(Cangialosi et al., 2026), 결합은 강도 점수 개선의 필수 조건이라기보다 강한 냉각, 느린 이동, 장기 예측에서 강도 변화를 물리적으로 일관되게 재현하기 위한 요건으로 보는 것이 적절하다. 둘째, 계절·기후 예측이다. 중기예보에서는 대기 초기조건의 영향이 지배적이지만, 아계절 이후로는 열용량이 큰 해양이 예측성의 핵심 저장소가 되며, ENSO·해양열파·장기 SST 편차(anomaly)가 대기 순환과 강수에 영향을 준다.

결합의 본질은 변수를 채널로 추가하는 데 있지 않고, 대기-해양 경계면에서 교환되는 플럭스(현열·잠열·복사·담수)와 응력(바람응력·파랑응력)을 어떻게 표현하느냐에 있다. 따라서 단순 결합(concatenation)보다, 별도의 결합 모듈(coupling module)에서 플럭스 연산자와 응력 연산자를 학습하고, 대기·지면·해양·해빙·파랑에 대해 성분별 인코더·디코더를 두되 공통 잠재 처리부에서 상호작용을 학습하는 구조가 바람직하다(Fig. 3). 최근 대기-해양 또는 표층 해양 결합을 시도한 연구들과(예: 대기·파랑·해빙을 하나의 모델 상태로 공동 모델링한 AIFS의 표층 해양 확장; Hahner et al., 2026) 대기-해양 결합 장기 적분을 보고한 DLESyM(Cresswell-Clay et al., 2025)은 이 방향의 초기 사례로 볼 수 있다. 다만 3차원 해양 전체를 포함하는 완전 결합과 그 장기 보존성 검증은 아직 초기 단계에 있다.

### 2.4 물리적 일관성과 보존성

앞의 세 요건이 표현의 유연성에 관한 것이라면, 물리적 일관성은 그 유연성이 비물리적 결과로 흐르지 않도록 제어하는 요건이다. 순수 트랜스포머·그래프 신경망 모델은 질량·에너지·수분·운동량 보존을 자동으로 만족하지 않는다(Bi et al., 2023; Lam et al., 2023). 단기 RMSE가 낮더라도 전체 대기 수분량이나 총에너지가 비현실적으로 변할 수 있으며, 이러한 보존 위반은 반복 적분에서 누적되어 장기 안정성(제5장)을 위협한다.

물리 일관성을 확보하는 접근은 크게 세 갈래로 볼 수 있다. 첫째, 학습 후처리 또는 구조적 제약으로 건조공기 질량·수분수지·총에너지 보존을 강제하는 방식이다. 둘째, 물리 정보 기반 기계학습(physics-informed ML)으로 방정식 잔차나 보존 제약을 손실함수에 포함하는 방식이다. 셋째, 물리 기반 역학코어를 유지하고 신경망은 닫히지 않은 항(미해상 물리과정, 오차 성장)만 학습하는 혼합 방식으로, NeuralGCM이 대표적이다(Kochkov et al., 2024). 본 논문은 이 가운데 어느 하나가 모든 과제에서 우월하다고 단정하기보다, 결합 모델에서는 특히 표면 플럭스의 닫힘과 해양 열·담수·염분 수지를 손실에 포함하는 것이 작은 플럭스 오차가 누적되어 장기 SST 표류로 이어지는 문제를 완화하는 데 중요하다고 본다. 이 점에서 물리 일관성은 제5장의 장기 안정성 요건과 인과적으로 직결된다.

한편 위의 세 접근이 물리 관계를 명시적으로 강제하는 방식이라면, 학습 전략을 통해 물리 관계를 암묵적으로 학습시키는 접근도 함께 발전해 왔다. 다단계 반복 적분을 학습 목표에 포함하는 방식(Lam et al., 2023; Watt-Meyer et al., 2025), 구면 대칭성과 회전 등변성을 아키텍처에 내재화하는 방식(Bonev et al., 2023), 기후모델 모의자료로 사전학습한 뒤 재분석으로 미세조정하는 방식(Rasp and Thuerey, 2021; Nguyen et al., 2023), 그리고 과도한 평활화를 줄이는 확산모형 등의 생성형 학습(Price et al., 2025)이 그 예이다. 실제로 학습자료에 없는 이상화 실험에서 Pangu-Weather가 지균 조정, 온대저기압 발달, 행성파 반응을 재현한 결과는 암묵적 학습이 유의미한 동역학적 관계를 획득할 수 있음을 보여 준다(Hakim and Masanam, 2024). 다만 암묵적 학습이 질량·에너지 보존을 자동으로 보장하는 것은 아니므로(Bonavita, 2024), 이는 명시적 제약을 대체하기보다 보완하는 수단으로 보는 것이 적절하다.

## 3. 자료 처리 및 예측 패러다임 요건

본 장은 모델이 무엇을 어떻게 학습하고(3.1), 초기 상태를 어떻게 확보하며(3.2), 불확실성을 어떻게 표현하고(3.3), 어떤 시간 범위까지 예측할 것인가(3.4)를 다룬다. 아키텍처가 모델의 뼈대라면, 본 장의 요건은 그 뼈대에 흐르는 정보와 예측의 방식에 해당한다.

### 3.1 이종 자료 학습

기존 AI 기상모델 다수는 ERA5와 같은 단일 재분석 자료를 중심으로 학습되었다(Bi et al., 2023; Chen et al., 2023a; Lam et al., 2023). 이 방식은 자료의 시공간적 일관성이 높아 중기예보 개발과 벤치마크에 유리하다. 그러나 재분석은 "관측된 진실"이 아니라 자료동화와 수치모델을 결합한 산출물이므로, 자료동화 시스템·모델 해상도·물리모수화·관측 분포의 영향을 받는다(Hersbach et al., 2020). 단일 재분석에만 의존하는 모델은 태풍 강도, 극한강수, 경계층, 해양 표층, 극지 해빙 등에서 그 편향을 그대로 학습할 수 있다.

대기·해양 파운데이션 모델이 지향하는 것은 단순한 중기 대기예보가 아니라 대기·해양·해빙·파랑·지면·기후 변동성을 포괄하는 범용 지구시스템 표현 학습이다. 이를 위해서는 대기 재분석(ERA5, MERRA-2 등), 운영 분석·예보장, 기후모델 자료(CMIP6; Eyring et al., 2016), 해양 재분석(GLORYS, ORAS5 등), 해빙·파랑 자료, 위성 관측, 그리고 부이·Argo·라디오존데 등 현장 관측을 함께 학습할 필요가 있다. ClimaX가 CMIP6 기반 이종 자료 학습 가능성을 제시하고(Nguyen et al., 2023), Aurora가 대규모 다종 지구시스템 자료를 사전학습에 활용하며(Bodnar et al., 2025), Prithvi WxC가 MERRA-2의 다수 변수를 사전학습에 사용한 것(Schmude et al., 2024)은 이 방향의 사례이다.

다만 이종 자료 학습은 자료를 단순 병합하는 문제가 아니다. 각 자료는 물리적 의미, 오차 특성, 시공간 해상도, 결측 구조, 자료동화 여부가 다르므로, 모델은 자료원·변수·수직좌표·시간 의미·불확실성을 명시적으로 부호화해야 한다. 즉 1) 자료원별 메타데이터(metadata, 자료 설명 정보) 임베딩, 2) 변수별 토큰화(tokenization; 각 변수를 모델이 한 번에 처리하는 단위로 분할·부호화하는 과정)와 결측 변수 가리기(masking), 3) 기압면·모델면·수심면을 아우르는 좌표 인식(coordinate-aware) 표현, 4) 순간·누적·평균·진단·관측·분석·모의 자료의 구분이 필요하다(Fig. 4). 특히 CMIP6와 같은 기후모델 자료는 현실 날씨의 정답이 아니라 물리적 다양성을 제공하는 모의 앙상블로 다루어야 하며, 편차 기반 학습과 자료원 편향 보정이 함께 요구된다.

<figure id="F4" class="paper-figure">
<img src="/images/AI_FoundationModel/fig04.webp" alt="Fig. 4." loading="lazy">
<figcaption><strong>Fig. 4.</strong> Heterogeneous data learning and AI-based data assimilation. The left panel shows how diverse Earth-system datasets—atmospheric reanalyses, operational analyses and forecasts, climate model simulations, ocean reanalyses, sea-ice and wave products, satellite and radar observations, and in situ observations—are integrated through metadata and token encoding (source embedding, variable tokenization, coordinate-aware representation, time-meaning encoding, missing-variable masks, and uncertainty encoding) into a common latent representation spanning the atmosphere, ocean, sea ice, and waves. The right panel shows an AI-based data assimilation (AI-DA) pathway in which a background state is combined with an analysis state—through a learned analysis operator with quality control and error-aware processing—to produce an initial state (x0 ± uncertainty) and ensemble initial conditions, which feed deterministic single-trajectory and probabilistic ensemble forecasts from t0 onward.</figcaption>
</figure>

### 3.2 인공지능 자료동화와 초기장 생성

현재 AI 기상모델의 더 근본적 약점은 예측 연산자가 아니라 초기장 의존성에 있다. 대부분의 모델은 ERA5로 학습하고 실시간 예측에서는 기존 물리 기반 자료동화 시스템이 생산한 분석장을 초기조건으로 사용한다(Bi et al., 2023; Lam et al., 2023). 즉 예측 단계는 AI가 수행하더라도 초기장 생성은 여전히 전통 자료동화에 의존하므로, 전체 예보 체계를 완전한 종단간 AI 시스템으로 보기는 어렵다. ECMWF 역시 AIFS 앙상블이 물리 기반 자료동화로 생성한 초기조건에 의존한다고 설명한다(Lang et al., 2024).

이 한계를 극복하려는 흐름이 AI 기반 자료동화(AI-DA)이다. Aardvark Weather와 GraphDOP은 물리 기반 자료동화가 산출한 분석장을 예보의 출발점으로 삼지 않는다는 공통점이 있으나, 관측을 활용하는 방식은 서로 다르다. Aardvark Weather는 관측으로부터 격자 초기장을 추정한 뒤 이를 자기회귀적으로 적분하여 지점 예보를 산출하므로 예측은 격자 상태공간에서 이루어지며, 사전학습 단계에서는 재분석 자료를 활용한다(Allen et al., 2025). 반면 GraphDOP은 재분석이나 분석장을 전혀 사용하지 않고 관측만으로 학습·초기화하며, 격자 상태를 거치지 않고 관측공간에서 미래 시점의 관측값을 직접 예측한다(Alexe et al., 2024). 한편 FengWu-4DVar는 4차원 변분동화의 틀 안에 AI 예보모델을 결합한 절충적 접근으로(Xiao et al., 2024), 위 두 방식과는 구분된다.

이러한 접근의 의의는 다음과 같다. 첫째, 재분석·분석장에 내재한 수치모델과 자료동화 체계의 편향을 예보의 출발점에서 제거한다. 둘째, 위성 관측의 고해상도·고빈도 정보를 중간 산출물을 거치지 않고 직접 활용한다. 셋째, 고성능 자료동화 체계를 자체적으로 운영하기 어려운 기관에서도 관측 자료와 사전학습된 모델만으로 예측을 산출할 수 있게 한다. 여기서 셋째 이점은 일차적으로 관측을 직접 입력으로 사용함으로써 외부 분석장에 대한 의존 자체가 사라지는 데서 비롯되며, 그 결과로 4차원 변분동화 운영에 수반되는 계산자원, 관측 전처리 체계, 배경오차 공분산 모델링, 전문 인력의 부담이 함께 줄어든다. 다만 이는 전지구 관측 자료에 대한 접근성과 사전학습에 사용된 자료의 대표성에 여전히 의존하는 조건부 이점이며, 관측 수집·전송, 품질관리, 기기 편향 감시, 결측과 관측망 변화에 대한 대응 체계도 여전히 필요하므로 이를 ‘인프라가 필요 없는 예보’로 확대 해석해서는 안 된다. 아울러 관측이 희박한 지역에서도 이러한 이점이 유지되는지는 아직 충분히 검증되지 않았다. 본 논문은 진정한 지구시스템 예측 시스템이 되려면 관측 → 분석 → 예측 → 검증의 전체 파이프라인이 모델 안으로 들어와야 한다고 보며, 이때 초기 상태의 불확실성을 함께 추정하는 것이 다음 절의 확률예측과 자연스럽게 연결된다(Fig. 4).

### 3.3 확률예측과 불확실성

기상과 해양은 본질적으로 비선형 혼돈계이므로, 초기조건·모델·자료 오차로 인해 하나의 결정론 예보만으로는 위험 의사결정에 충분하지 않다. 초기 AI 모델의 성공은 대체로 결정론 예보에서 나타났으나(Bi et al., 2023; Lam et al., 2023), 태풍·집중호우·폭염·해양열파처럼 분포의 꼬리에서 발생하는 고영향 현상에서는 “가장 그럴듯한 하나의 예측”보다 “가능한 시나리오의 범위와 확률”이 더 중요하다.

확률예측 접근으로는 확산모형 기반 생성 앙상블이 대표적이다. GenCast는 확산 과정으로 다수의 미래장을 생성하여 ECMWF 앙상블 대비 우수한 중기 확률예보 성능을 보고하였다(Price et al., 2025). 운영 측면에서는 ECMWF가 CRPS(연속순위확률점수) 기반 학습을 활용한 AIFS 앙상블을 운영화하였다(Lang et al., 2024). 본 논문은 차세대 모델이 결정론 예보 기량뿐 아니라 확률예보 기량을 핵심 요건으로 갖추어야 하며, 예측을 단일 사상이 아니라 조건부 분포 p(x<sub>t+</sub>Δ<sub>t</sub>| x<sub>t</sub>, observations)의 추정으로 다루어야 한다고 본다(Fig. 5). 이때 앙상블의 신뢰도(reliability)와 보정(calibration), 그리고 앙상블 분산과 예보 기량의 균형(spread-skill relationship)이 함께 평가되어야 하며(제5장), 각 앙상블 멤버가 물리적으로 가능한 궤적이 되도록 하는 물리 일관성(제2장)이 전제된다.

<figure id="F5" class="paper-figure">
<img src="/images/AI_FoundationModel/fig05.webp" alt="Fig. 5." loading="lazy">
<figcaption><strong>Fig. 5.</strong> Deterministic versus probabilistic prediction and the forecast-horizon spectrum. The left panel contrasts a deterministic forecast, which produces a single trajectory from an initial state (xₜ), with a probabilistic ensemble, which represents the forecast as a conditional distribution p(xₜ₊Δₜ | xₜ, observations) and supports scenario generation, uncertainty quantification, and spread-skill assessment. The right panel shows the forecast-horizon spectrum from nowcasting (minutes-hours) through short-range (hours-3 days), medium-range (3&#126;15 days), subseasonal (2&#126;6 weeks), and seasonal (1&#126;6 months) to climate (years-decades) prediction. As lead time increases, the dominant source of predictability shifts from atmospheric initial conditions to land-ocean-sea-ice memory and boundary forcing and climate variability, and as uncertainty grows with lead time, deterministic skill gives way to increasingly essential probabilistic information.</figcaption>
</figure>

### 3.4 예측기간의 확장

기존 AI 모델의 주된 성과는 약 1\~15일의 중기예보에 집중되어 있다(Lam et al., 2023; Lang et al., 2024; Price et al., 2025). 그러나 지구시스템 응용은 초단기(수 시간), 중기(3\~15일), 연장중기·아계절(2\~6주), 계절(1\~6개월), 장기 해양·기후(수개월\~수십년)에 이르는 넓은 범위를 요구한다. 아계절로의 확장을 시도하여 ECMWF S2S 대비 강수·MJO 예측을 개선한 FuXi-S2S(Chen et al., 2024), 날씨에서 아계절을 매끄럽게 연결하려는 후속 모델들, 그리고 단기예보와 장기 기후모의를 함께 평가한 NeuralGCM(Kochkov et al., 2024)은 이러한 확장의 사례이지만, 하나의 모델로 모든 시간 범위를 매끄럽게(seamless) 처리하는 체계는 아직 정립되지 않았다.

예측기간 확장의 핵심은 시간 규모마다 지배적인 예측성 원천이 다르다는 점에 있다. 중기까지는 대기 초기조건이, 아계절 이후로는 해양·지면·해빙의 느린 기억이 예측성을 좌우한다. 따라서 예측기간 확장은 시간 표현(2.2)·결합(2.3)·확률(3.3)·장기 안정성(제5장) 요건과 분리될 수 없으며, 예측기간이 길어질수록 결정론 예보의 의미가 약해지고 확률예보가 사실상 필수가 된다는 점에서 본 절의 논의는 3.3절로 수렴한다.

## 4. 확장성 및 응용 요건

본 장은 파운데이션 모델이 현실 문제를 해결하는 능력, 즉 공간 규모를 어떻게 연결하고(4.1), 특화 응용으로 어떻게 적응하며(4.2), 고영향 극한현상을 어떻게 표현할 것인가(4.3)를 다룬다. 여기서 4.1과 4.2는 흔히 함께 묶여 혼동되므로, 본 논문은 4.1을 아키텍처적 공간 규모 연결의 문제로, 4.2를 학습 방법론의 문제로 명확히 구분한다.

### 4.1 전지구-지역-국지 다중규모 응용

대기·해양 현상은 공간 규모가 매우 넓다. 행성파·제트·ENSO·해양순환은 전지구 또는 대양 규모에서, 태풍 강도·집중호우·산악풍·연안 용승은 지역 또는 국지 규모의 고해상도 구조에서 결정된다. 그러나 기존 AI 모델 다수는 약 25 km에 해당하는 0.25° 전지구 격자에 기반하므로(Bi et al., 2023; Lam et al., 2023), 태풍 내핵 구조, 눈벽(eyewall), 대류성 강수, 복잡지형 바람, 연안 해양을 직접 표현하기에는 부족하다. 반대로 제한영역(regional) 고해상도 모델만 사용하면 전지구 대규모 순환과 원격상관을 놓치고 경계조건 오류에 취약해진다.

따라서 본 절의 요건은 전지구 배경장과 지역·국지 고해상도 현상을 하나의 체계에서 연결하는 다중규모 예측이다. 이는 2.1절의 가변해상도 격자망과 직접 연결되며, 전지구 폐곡면을 유지하면서 관심 영역에 해상도를 집중하는 신축 격자망(stretched mesh; Nipen et al., 2026), 계층적 HEALPix, 그래프 병합·복원(pooling·unpooling), 그리고 태풍·한반도·산악·연안을 중심으로 한 적응적 정련(adaptive refinement)이 후보가 된다(Fig. 6). 지역 고해상도화는 단순 영상 초해상화처럼 다루어서는 안 되며, 바람·기압·수분·강수의 보존성과 지형 강제력을 만족해야 한다. 본 논문은 전지구 예측과 지역 예측을 별도 모델로 분리하기보다, 하나의 모델 안에서 영역 토큰(domain token) 또는 과제 토큰(task token)으로 처리하는 통합형 구조가 경계조건 오류를 줄이는 데 바람직하다고 본다.

<figure id="F6" class="paper-figure">
<img src="/images/AI_FoundationModel/fig06.webp" alt="Fig. 6." loading="lazy">
<figcaption><strong>Fig. 6.</strong> Global-to-local multi-scale prediction and fine-tuning for specialized applications. The left panel shows a global-to-local multi-scale connection in which nested global, regional (e.g., the Korean Peninsula), and local (e.g., coastal) grids are handled by one model that remains consistent across scales. The right panel shows a fine-tuning pathway in which a globally pretrained foundation model is adapted to specialized applications through parameter-efficient fine-tuning using adapters, LoRA, and prompt and task tokens; example applications include tropical-cyclone intensity, offshore wind and waves, high-resolution downscaling, extreme precipitation, and storm surge.</figcaption>
</figure>

### 4.2 미세조정을 통한 특화 모델 확장

파운데이션 모델의 가치는 사전학습 자체가 아니라, 제한된 자료와 계산자원으로 다양한 하류 과제에 빠르게 적응하는 능력에 있다. 4.1절이 “공간 규모를 어떻게 연결하는가”라는 아키텍처 문제라면, 본 절은 “대규모 모델을 어떻게 특정 목적에 적응시키는가”라는 학습 방법론 문제이다. 두 요건은 고해상도 지역 응용에서 자주 함께 등장하지만, 다중규모 동역학(4.1)과 미세조정 방법론(4.2)은 구분되어야 한다.

대기-해양에서 미세조정이 필요한 응용은 태풍 진로·강도, 극한강수, 해상풍·파랑·폭풍해일, 해양열파·해류, 해빙, 대기질, 고해상도 상세화(downscaling), 물리모수화(중력파·대류·해양혼합) 등 폭넓다. ClimaX는 사전학습 모델이 사전학습에 없던 변수·시공간 규모 과제로 확장될 수 있음을 보였고(Nguyen et al., 2023), Aurora는 고해상도 기상·대기질·파랑·태풍 진로 등으로의 미세조정을 직접 제시하였으며(Bodnar et al., 2025), Prithvi WxC는 반복 적분(rollout) 예보, 즉 이전 예측을 다시 입력으로 넣어 예측을 이어 가는 자기회귀적 적분과 상세화, 중력파 플럭스 모수화, 극한현상 추정 등의 미세조정 절차를 공개 자료로 함께 제공하였다(Schmude et al., 2024). 전체 파라미터를 갱신하는 대신 어댑터(adapter), 프롬프트(prompt), 저계수 적응(low-rank adaptation, LoRA)과 같이 사전학습된 가중치는 대부분 고정한 채 소수의 추가 파라미터만 학습하는 파라미터 효율적 미세조정(parameter-efficient fine-tuning, PEFT)을 적용하면(Hu et al., 2021), 대형 모델을 제한된 자원으로 다수의 응용에 적용할 수 있다(Fig. 6). 본 논문은 미세조정 지원, 특히 PEFT와 과제 토큰을 통한 효율적 적응이 파운데이션 모델과 단일 목적 예보모델을 구분하는 핵심 요건이라고 본다.

### 4.3 극한현상과 극단 위험

평균장을 잘 맞추는 모델이 반드시 극한을 잘 표현하는 것은 아니다. 평균제곱오차 기반 학습은 자주 발생하는 정상 상태를 더 잘 맞추도록 모델을 유도하므로, 드물고 강한 사건의 강도와 빈도를 과소예측하는 경향이 보고된다. 실제로 기록 경신(record-breaking) 수준의 폭염·한파·강풍 사건에서는 ECMWF HRES가 GraphCast·Pangu-Weather·FuXi보다 거의 모든 선행시간에서 일관되게 낮은 예보 오차를 보였고, AI 모델은 기록 경신 사건의 빈도와 강도를 모두 과소평가하는 경향이 보고되었으며(Zhang et al., 2025), 태풍에 대한 기후학적(climatological) 벤치마킹에서도 AI 모델이 경로 밀도·이동속도·외곽 크기 분포는 잘 재현하는 반면, 최대풍 반경과 같은 내부 구조를 과대모의하고 경도풍 균형(gradient wind balance)을 만족하지 않는 경우가 많아 물리적 현실성에 한계가 지적되었다(Weng and Gori, 2026). Aurora의 사건 기반(event-based) 극한 평가에서도 일부 장기 선행예측에서 지표 영향 진폭이 약화되는 양상이 보고된 바 있다(Bodnar et al., 2025).

극한현상은 분포의 꼬리에서 발생하므로 평균 상태 예측만으로는 위험을 충분히 표현할 수 없으며, 본 요건은 확률예측(3.3)과 강하게 결합된다. 극한의 위험을 정량화하려면 1) 확률분포의 꼬리를 직접 표현하는 생성형 확률모델, 2) 드문 고영향 사건에 가중치를 부여하는 극단값 인식(tail-aware) 손실, 3) 평균 RMSE가 놓치는 실패 양식을 드러내는 사건 기반 평가(제5장)가 함께 필요하다. 본 논문은 차세대 모델이 평균장 예측 모델을 넘어, 극한 사건을 명시적으로 학습하고 평가하는 위험 인식(risk-aware) 모델이 되어야 한다고 본다. 특히 태풍·폭풍해일·집중호우가 동시에 발생하는 복합재해(compound hazard)의 표현은 사회적 수요가 크지만 현재 가장 취약한 영역으로, 향후 연구의 중요한 방향이다.

## 5. 신뢰성, 운영, 자료 관리 요건

앞의 세 장이 모델의 성능과 표현 능력에 관한 것이라면, 본 장은 그 모델을 현업에서 신뢰하고 운영하기 위한 요건을 다룬다. 구체적으로 장기 안정성(5.1), 평가 표준화(5.2), 해석가능성(5.3), 운영 가능성(5.4), 자료 관리 체계와 재현성(5.5)이다(Fig. 7).

<figure id="F7" class="paper-figure">
<img src="/images/AI_FoundationModel/fig07.webp" alt="Fig. 7." loading="lazy">
<figcaption><strong>Fig. 7.</strong> Reliability and operational trust pipeline for an atmosphere-ocean AI foundation model—trust requires a chain, not a single score. The pipeline proceeds through five stages: (1) physical consistency and conservation constraints, including mass conservation, moisture and energy budgets, momentum consistency, and surface-flux closure; (2) long-term stability and climate-drift control through climatology preservation, anomaly-based learning, flux correction, and long-term statistics; (3) multi-layer benchmark and coupled-process evaluation, moving beyond RMSE-only scores to a dashboard covering tropical cyclones, ENSO, the sea-ice edge, the mixed layer, and air-sea fluxes, assessed by mean-state accuracy, extremes, probabilistic calibration, and coupled-process realism; (4) interpretability and physical diagnostics—attribution, variable relevance, failure diagnosis, mechanistic interpretation, and physical checks such as tropical-cyclone responses to vertical wind shear, ocean heat content, SST, and cold wakes; and (5) operations, MLOps, and data governance, including low latency, version control, real-time monitoring, reproducibility, and FAIR data lineage.</figcaption>
</figure>

### 5.1 장기 안정성과 기후 표류 제어

장기 안정성은 모델을 반복 적분하거나 긴 예측기간으로 확장할 때 예측장이 비현실적 기후 상태로 붕괴하거나 장기 평균장이 서서히 어긋나는 현상을 억제하는 능력이다. 이는 2.4절의 물리 일관성과 동일한 인과사슬 위에 있다. 즉 보존 법칙 위반이 누적되면 기후 표류로 나타나므로, 물리 제약은 그 자체가 목적이 아니라 장기 안정성을 확보하기 위한 해결 수단으로 이해하는 것이 적절하다.

기후 표류는 전지구 평균기온·SST의 비현실적 변화, 해양열용량 표류, 해빙 면적의 비현실적 변화, 수문순환 불균형, 대기상한 복사수지(TOA radiation) 불균형, ENSO·MJO·계절성의 약화 또는 과장, 앙상블 분포의 과소·과대 성장 등으로 나타난다. 단기·중기예보 모델은 10\~15일 범위의 RMSE·ACC로 평가되지만(Lam et al., 2023), 아계절 이후로 확장되는 모델은 특정 시각의 오차뿐 아니라 장기 적분 동안 현실적 기후 평균장과 변동성을 유지하는지를 함께 검증해야 한다. NeuralGCM이 물리 역학코어를 유지하여 장기 기후모의 가능성을 보인 것(Kochkov et al., 2024)과, 질량·수분을 엄밀히 보존하며 장기 안정 적분을 달성한 대기 에뮬레이터(emulator) ACE2(Watt-Meyer et al., 2025), 그리고 이와는 별개로 대기-해양 결합 장기 적분을 보고한 DLESyM(Cresswell-Clay et al., 2025)은 이 요건을 직접 겨냥한 사례이다. ACE2를 혼합층(slab) 해양 모델과 결합하여 CO2 변화에 대한 기후 민감도까지 학습시킨 확장(ACE2-SOM)은 후속 연구에서 보고되었다(Clark et al., 2025). 나아가 ACE2를 NEMO 전(全)수심 역학 해양모델과 상호작용적으로 결합하여 70년 규모 적분을 수행한 ACE2-NEMO도 보고되었는데, 이는 기계학습 대기가 전수심 역학 해양과 상호작용한 최초의 수십년 규모 적분으로 제시되었다(Antonio et al., 2026). 다만 비평형 시나리오에서의 에너지 보존에는 여전히 한계가 보고되며(Clark et al., 2025), 결합 되먹임의 현실성 측면에서도 열대 태평양의 대기 되먹임이 약해 엘니뇨 유사 변동의 진폭이 비현실적으로 작게 모의되는 문제가 지적되었다(Antonio et al., 2026). 본 논문은 장기 안정성을 위해 기후 평균장 보존(climatology-preserving) 제약, 편차 기반 학습, 플럭스 보정, 그리고 장기 통계 검증이 결합 모델에서 특히 필요하다고 본다.

### 5.2 평가체계와 벤치마크 표준화

파운데이션 모델은 다수의 과제를 수행하므로, 단일 지표나 단일 과제로 평가하면 강점과 약점을 제대로 드러낼 수 없다. WeatherBench와 그 후속인 WeatherBench 2는 자료 기반 전지구 중기예보를 물리모델과 동일한 방식으로 비교할 수 있는 공개 평가 프레임워크를 제공하여 분야 발전에 기여하였다(Rasp et al., 2024). 그러나 이러한 중기 대기예보 중심 벤치마크만으로는 해양·해빙·결합·기후·확률·극한·장기 안정성을 포괄하는 파운데이션 모델의 범용성을 검증하기 어렵다.

따라서 본 논문은 평가체계가 다음 층위를 분리하여 다루어야 한다고 본다. 즉 1) 평균장 정확도, 2) 동역학 구조 재현성, 3) 극한현상 예측력, 4) 확률예보 보정도, 5) 결합 과정 재현성(태풍 냉수대, ENSO 위상·진폭, 혼합층 깊이, 해빙 가장자리, 대기-해양 플럭스 닫힘), 6) 장기 안정성, 7) 지역·국지 응용 성능, 8) 계산 효율성, 9) 분포 이탈(out-of-distribution) 일반화이다. 특히 평균 RMSE가 놓치는 고영향 사건을 드러내는 사건 기반 평가(4.3)와 결합 현상 중심 지표는 기존 벤치마크에서 표준화가 미흡하므로, 대기·해양 파운데이션 모델을 위한 확장된 표준 벤치마크의 정립이 필요하다(Fig. 7).

### 5.3 해석가능성과 물리 진단

예측 결과가 재해 대응과 정책 결정에 사용되는 만큼, 모델이 맞거나 틀렸다는 사실만으로는 충분하지 않으며 예측의 물리적 근거와 실패 원인을 진단할 수 있어야 한다. 대규모 신경망을 사용하는 파운데이션 모델은 블랙박스 문제가 더 심각하므로, 어떤 영역·변수·연직층이 예측에 기여했는지, 태풍 강도 예측에서 해양열용량과 연직시어를 실제로 사용했는지 등을 분석할 수 있어야 한다.

해석가능성 접근으로는 SHAP·적분기울기(integrated gradients)·Grad-CAM 등 사후 귀인(attribution) 기법, 잠재 표현을 직접 분석하여 모델 내부의 작동 기제를 규명하려는 접근(mechanistic interpretability), 그리고 물리 구조가 일부 보존되어 진단이 상대적으로 용이한 혼합 모델이 있다. Aurora가 적분기울기 기반 귀인으로 단기·장기 예보의 정보 사용 차이를 분석한 것(Bodnar et al., 2025)과 NeuralGCM의 물리 역학코어가 진단 가능성을 높이는 것(Kochkov et al., 2024)이 그 예이다. 다만 귀인이 곧 인과적 물리 이해를 의미하지는 않으므로, 본 논문은 해석가능성을 부가 기능이 아니라 모델을 과학적·운영적으로 신뢰하기 위한 요건으로 본다.

### 5.4 계산 효율성과 운영 가능성

AI 모델의 대표적 장점으로 빠른 추론 속도가 꼽히지만, 파운데이션 모델 규모로 확장되면 학습비용, 자료 입출력, 앙상블 생산비용, 저장·운영 유지비용이 새로운 병목이 된다. GraphCast가 10일 예측을 1분 이내에 산출하고(Lam et al., 2023), ECMWF가 AIFS를 운영예보에 도입한 것(Lang et al., 2024; ECMWF, 2025a, 2025b)은 추론·운영 측면의 진전을 보여 준다. 그러나 전지구 3차원 대기·해양장, 해빙·파랑, 다종 관측을 다루고 앙상블·지역 정련·다수 하류 과제·장기 적분·미세조정까지 지원하려면, 대규모 분산 학습의 확장성, 자료 입출력 처리량, 그리고 현업이 요구하는 지연시간(latency)과 신뢰성을 만족해야 한다. 따라서 계산 효율성과 운영 가능성은 부가 요건이 아니라 핵심 설계 요건이며, 모델 갱신·버전 관리·장애 대응·성능 감시를 포괄하는 기계학습 운영 체계(machine learning operations, MLOps)가 함께 요구된다. MLOps는 학습된 모델을 실제 현업 환경에 배포한 뒤 지속적으로 갱신·감시·복구하는 일련의 관리 절차를 가리키며, 수치예보 현업에서의 모델 사이클 관리에 대응하는 개념으로 이해할 수 있다.

### 5.5 자료 관리 체계, 재현성, 공개성

파운데이션 모델은 재분석·운영예보·기후모델·해양재분석·위성·현장관측 등 다양한 자료를 결합하므로, 자료의 출처·품질·라이선스·전처리·학습 및 검증 분할·모델 버전·코드·평가 절차가 투명하게 관리되어야 한다. 자료 계보가 불투명하면 성능을 재현할 수 없고, 모델 간 공정한 비교가 어려우며, 학습-검증 누수(leakage)를 확인하기 어렵고, 특정 자료원의 편향을 모델 성능으로 오인할 수 있다. 예컨대 어떤 모델이 태풍 진로를 잘 예측할 때, 그 성능이 재분석 구조에서 온 것인지, 운영예보를 사전학습했기 때문인지, 최적 경로(best track) 자료를 간접적으로 학습했기 때문인지, 또는 검증기간과 유사한 사례가 학습자료에 포함되었기 때문인지 구분할 수 있어야 한다.

이 점에서 자료와 산출물을 찾기 쉽고(findable), 접근 가능하며(accessible), 상호운용 가능하고(interoperable), 재사용 가능하게(reusable) 관리하는 FAIR 원칙(Wilkinson et al., 2016)과, 공개 학습·검증 자료 및 평가 프레임워크를 제공하는 WeatherBench 2의 방향(Rasp et al., 2024)은 모범적이다. 본 논문은 대기·해양 파운데이션 모델이 단지 큰 자료로 학습한 모델이 아니라, 자료 계보가 추적 가능하고 전처리가 재현 가능하며 평가가 검증 가능한 과학적 산출물이어야 한다고 본다.

## 6. 결론 및 토의

대기·해양 인공지능 파운데이션 모델의 정의가 추상적 선언이 아니라 구체적 요건의 집합으로 제시되어야 한다는 인식에서 출발하여, 광범위한 요건을 네 개의 대주제—아키텍처 및 동역학 설계, 자료 처리 및 예측 패러다임, 확장성 및 응용, 신뢰성·운영·자료 관리—로 구조화하였다. 진정한 파운데이션 모델은 단일 재분석에 기반한 고성능 중기 대기예보모델이 아니라, 유연한 공간·시간 표현 위에서 대기와 해양을 양방향으로 결합하고, 이종 자료와 관측을 직접 학습하며, 불확실성을 확률로 표현하고, 다중규모·다목적으로 확장 가능하면서, 물리적으로 일관되고 장기적으로 안정하며, 표준화된 방식으로 평가되며, 자료와 모델의 관리 체계가 투명하게 공개되는 모델이다.

본 논문이 제시한 요건들은 독립적 점검 항목이 아니라 서로 맞물린 체계로 이해되어야 한다(Table 2). 공간·시간의 유연한 표현은 대기-해양 결합과 다중규모 응용의 전제가 되고, 물리 일관성은 장기 안정성의 직접적 원인이며, 확률예측은 예측기간 확장과 극한현상 모두의 공통 기반이 된다. 또한 이종 자료 학습과 AI 자료동화는 모델을 단일 재분석의 편향에서 벗어나게 하는 동시에 자료 관리 체계와 평가 표준화의 부담을 키운다. 이처럼 요건들은 한 축을 강화하면 다른 축의 요구가 함께 커지는 구조를 가지므로, 파운데이션 모델의 정의는 개별 기량의 합이 아니라 이 요건들의 균형으로 규정되는 것이 타당하다.

<figure id="T2" class="paper-table">
<figcaption><strong>Table 2.</strong> Mapping of the 16 specific requirements to the four overarching themes and their core design principles. For each requirement, the section in which it is discussed is given together with a summary of the core design principles needed to satisfy it.</figcaption>
<div class="paper-table__scroll"><table>
<thead><tr><th>Theme</th><th>Specific requirement</th><th>Section</th><th>Core design principle</th></tr></thead>
<tbody>
<tr><td>1. Architecture and dynamics</td><td>Spherical spatial representation</td><td>2.1</td><td>Grid-flexible shared latent spherical mesh; conservative regridding</td></tr>
<tr><td>1. Architecture and dynamics</td><td>Temporal representation</td><td>2.2</td><td>Δt conditioning; multi-rate temporal coupling</td></tr>
<tr><td>1. Architecture and dynamics</td><td>Atmosphere-ocean-sea-ice coupling</td><td>2.3</td><td>Component-wise encoders and decoders plus a flux-coupling module</td></tr>
<tr><td>1. Architecture and dynamics</td><td>Physical constraints and conservation</td><td>2.4</td><td>Conservation constraints, physics-informed losses, hybrid models</td></tr>
<tr><td>2. Data and prediction</td><td>Learning from heterogeneous Earth system data</td><td>3.1</td><td>Encoding of data source, variable, coordinate, and temporal semantics</td></tr>
<tr><td>2. Data and prediction</td><td>AI-based data assimilation and initialization</td><td>3.2</td><td>Direct learning from observations; end-to-end generation of initial fields</td></tr>
<tr><td>2. Data and prediction</td><td>Deterministic and probabilistic prediction</td><td>3.3</td><td>Conditional distribution forecasting; calibration and reliability</td></tr>
<tr><td>2. Data and prediction</td><td>Multi-time-scale predictability</td><td>3.4</td><td>Separation of predictability sources by time scale; seamless extension</td></tr>
<tr><td>3. Scaling and applications</td><td>Global-regional-local multi-resolution extension</td><td>4.1</td><td>Variable-resolution mesh; unified domain and task tokens</td></tr>
<tr><td>3. Scaling and applications</td><td>Parameter-efficient fine-tuning</td><td>4.2</td><td>Efficient adaptation via PEFT and task tokens</td></tr>
<tr><td>3. Scaling and applications</td><td>Extreme events and tail risk</td><td>4.3</td><td>Risk-aware models, tail-weighted losses, event-based evaluation</td></tr>
<tr><td>4. Reliability and operations</td><td>Long-term stability and climate-drift control</td><td>5.1</td><td>Preservation of climatological values, flux correction, validation of long-term statistics</td></tr>
<tr><td>4. Reliability and operations</td><td>Standardized verification framework</td><td>5.2</td><td>Extended benchmarks centred on multiple levels and coupled phenomena</td></tr>
<tr><td>4. Reliability and operations</td><td>Interpretability and physical diagnostics</td><td>5.3</td><td>Attribution, mechanistic interpretation, physical diagnostics</td></tr>
<tr><td>4. Reliability and operations</td><td>Operational readiness</td><td>5.4</td><td>Distributed-training scalability, latency, MLOps</td></tr>
<tr><td>4. Reliability and operations</td><td>Data governance and reproducibility</td><td>5.5</td><td>FAIR principles, reproducibility, open evaluation</td></tr>
</tbody>
</table></div>
</figure>

성숙도 관점에서 보면 요건별 진척은 고르지 않다(Fig. 8). 전지구 중기 대기예보, 결정론 예측 정확도, 추론 속도는 이미 상당히 성숙하여 다수의 변수에서 전통 NWP에 필적하거나 이를 능가한다(Bi et al., 2023; Lam et al., 2023; Lang et al., 2024). 확률예측 역시 빠르게 성숙하고 있다(Price et al., 2025). 반면 대기-해양 양방향 결합, 3차원 해양을 포함한 장기 안정성, 극한현상과 복합재해의 표현, AI 자료동화 기반 종단간 체계, 그리고 결합 현상 중심의 평가 표준화는 아직 초기 단계에 있다(Bodnar et al., 2025; Cresswell-Clay et al., 2025). 따라서 “파운데이션 모델”이라는 명칭이 곧 모든 요건의 충족을 의미하지는 않으며, 현재 대부분의 모델은 일부 요건에서만 성숙해 있다는 점을 분명히 인식할 필요가 있다.

<figure id="F8" class="paper-figure">
<img src="/images/AI_FoundationModel/fig08.webp" alt="Fig. 8." loading="lazy">
<figcaption><strong>Fig. 8.</strong> Maturity of foundation-model requirements and the pathway toward an Earth-system digital twin. The left panel maps the 16 requirements proposed in this paper onto four themes—architecture and dynamics, data and prediction, scalability and application, and reliability, operations, and governance—and qualitatively classifies each requirement as mature, developing, or early stage based on the current literature. Probabilistic prediction is relatively mature and most requirements are in the developing stage, whereas two-way atmosphere-ocean-sea-ice coupling, AI data assimilation and initial-state generation, extremes and tail risk, compound-hazard applications, and long-term stability and climate-drift control remain early-stage challenges. As the right panel shows, balanced maturation of these requirements enables a mature atmosphere-ocean AI foundation model—providing a coupled Earth-system state, probabilistic scenarios, physically consistent rollouts, multi-scale applications, and operational governance—that can evolve into an Earth-system digital twin supporting fast probabilistic forecasting, counterfactual (what-if) experiments, compound-hazard assessment (e.g., tropical cyclones, extreme rainfall, storm surge, ocean waves, and coastal flooding), and a decision-support platform for risk-informed policy, disaster response, climate adaptation, and resource planning.</figcaption>
</figure>

특히 주목하는 미해결 과제는 태풍 구조 예측과 해양 되먹임이다. 경로 예측에서는 AI 모델이 이미 상당한 성능을 보이고, 최근 태풍 특화 모델은 일부 해역·예측시간의 공식 시즌 검증에서 강도 오차를 줄였다(Cangialosi et al., 2026). 그러나 최대풍속반경, 강풍반경, 강수 비대칭성, 경도풍 균형과 같은 내부 구조, 그리고 해양 냉각 되먹임의 물리적 재현은 여전히 검증이 부족하다. 이는 우연이 아니라 본 논문이 정리한 요건들이 가장 첨예하게 교차하는 지점이기 때문이다. 태풍 강도는 고해상도 공간 표현, 대기-해양 결합과 냉수대 되먹임, 극한과 급강화의 극단 위험, 확률적 강도 분포를 동시에 요구한다. 전지구 AI 모델은 이미 여러 기관이 강점을 확보한 영역이지만, 범용 AI 모델의 태풍 강도 과소예측을 고해상도 물리제약 지역 정련으로 보정하는 분야는 상대적으로 덜 개척되어 있어, 연구 차별성과 실용성이 모두 큰 방향으로 판단된다.

요건들을 충분히 갖춘 파운데이션 모델은 단순 예보기를 넘어 지구시스템 디지털 트윈(digital twin)의 핵심 엔진으로 기능할 수 있다(Fig. 8). 해석가능성·진단에서 다룬 개입 실험(counterfactual experiment), 즉 특정 변수나 영역을 의도적으로 바꾸어 예측 변화를 살피는 능력과, 극한·복합재해의 위험 평가를 결합하면, 모델은 “무엇이 일어날 것인가”를 넘어 “만약 \~라면 어떻게 달라지는가”라는 질문에 답하는 정책 의사결정 플랫폼이 될 수 있다. 이러한 확장은 빠른 추론과 확률적 시나리오 생성이라는 AI 모델의 강점을 활용하는 자연스러운 방향이지만, 그만큼 물리 일관성, 장기 안정성, 자료 관리 체계의 요구 수준도 높아진다.

본 논문에는 몇 가지 한계가 있다. 첫째, 새로운 모델을 구축·검증한 것이 아니라 기존 연구를 종합하여 요건을 정리한 전망 논문이므로, 제시한 설계 원칙은 실증적으로 검증된 결론이 아니라 문헌에 근거한 저자의 주장에 해당한다. 둘째, 관련 분야는 2025\~2026년에도 빠르게 변하고 있어, 특히 해양·결합·자료동화 분야의 최신 모델은 일차 출처 확인 범위에서 보수적으로 인용하였다. 향후 과제로는 1) 여기에서 제시한 요건 체계를 정량적 점검표로 구체화하고, 2) 결합 현상과 극한현상을 포함하는 확장 벤치마크를 정립하며, 3) 태풍 강도·구조에 특화된 물리제약 지역 정련 모듈을 실제로 구축·검증하는 일을 들 수 있다.

## 감사의 글

이 논문의 완성도를 높일 수 있도록 건설적인 의견을 주신 심사위원께 감사를 드립니다. 이 연구는 2026년도 제주대학교 교원성과지원사업에 의하여 수행되었습니다.

## Appendix A. Glossary of Term

Key machine-learning and modeling terms, which appear in the main text alongside their Korean equivalents, are listed below in alphabetical order.

<figure id="TA1" class="paper-table">
<div class="paper-table__scroll"><table>
<thead><tr><th>English</th><th>Korean</th><th>Brief Definition</th></tr></thead>
<tbody>
<tr><td>adapter</td><td>어댑터</td><td>A small trainable module inserted between the layers of a pretrained model. Only the adapter is trained, and the backbone weights are kept frozen.</td></tr>
<tr><td>anomaly</td><td>편차</td><td>The departure of a variable from its climatological mean</td></tr>
<tr><td>attention / cross-attention</td><td>어텐션 / 교차 어텐션</td><td>An operation that computes relevance weights among input elements and uses them to combine information selectively. Cross-attention applies this operation between two different information sources.</td></tr>
<tr><td>autoregressive</td><td>자기회귀</td><td>A prediction scheme in which each forecast is fed back as the input for the next forecast step.</td></tr>
<tr><td>climate drift</td><td>기후 표류</td><td>The gradual departure of the simulated mean climate from the real climate during long-term integration.</td></tr>
<tr><td>data governance</td><td>자료 관리 체계</td><td>The procedures and principles for managing the provenance, quality, licensing, preprocessing, and versioning of data in a traceable manner.</td></tr>
<tr><td>embedding</td><td>임베딩</td><td>A representation that maps categorical or auxiliary information into real-valued vectors that a neural network can process.</td></tr>
<tr><td>encoder / decoder</td><td>인코더 / 디코더</td><td>The encoder maps inputs to an internal representation. The decoder maps the internal representation back to the target format.</td></tr>
<tr><td>eyewall</td><td>눈벽</td><td>The ring of deep convection surrounding the eye of a tropical cyclone, where the maximum winds occur.</td></tr>
<tr><td>flow matching</td><td>흐름 정합</td><td>A generative modeling technique that learns a continuous transformation path from a noise distribution to the data distribution.</td></tr>
<tr><td>foundation model</td><td>파운데이션 모델</td><td>A general-purpose model pretrained on large-scale data that can be adapted to a wide range of downstream tasks.</td></tr>
<tr><td>grid / mesh</td><td>격자 / 격자망</td><td>A grid is the regular array on which data are stored and distributed. A mesh is the structure of nodes and edges that discretizes the sphere for the model’s internal computations.</td></tr>
<tr><td>HEALPix</td><td>HEALPix 격자</td><td>Hierarchical Equal Area isoLatitude Pixelization. An equal-area grid system that hierarchically partitions the sphere into cells of identical area.</td></tr>
<tr><td>latent representation</td><td>잠재 표현</td><td>An intermediate representation in which the model stores a compressed form of the physical variables.</td></tr>
<tr><td>lead time</td><td>선행시간</td><td>The time interval from the initial time to the forecast valid time</td></tr>
<tr><td>LoRA (Low-Rank Adaptation)</td><td>저계수 적응</td><td>A fine-tuning technique that approximates weight updates with low-rank matrices, so that only a small number of parameters are trained.</td></tr>
<tr><td>masking</td><td>가리기</td><td>A procedure that flags missing or unused inputs so that they are excluded from computation.</td></tr>
<tr><td>MLOps</td><td>기계학습 운영 체계</td><td>Operational practices covering the deployment, version control, monitoring, and recovery of trained models.</td></tr>
<tr><td>PEFT</td><td>파라미터 효율적 미세조정</td><td>A family of methods that adapt large models by updating only a subset of parameters rather than all of them.</td></tr>
<tr><td>rollout</td><td>반복 적분</td><td>The procedure of applying a model autoregressively and repeatedly to extend the forecast horizon.</td></tr>
<tr><td>spectral operator</td><td>스펙트럼 연산자</td><td>An operator defined in wavenumber space that represents global interactions efficiently.</td></tr>
<tr><td>spread-skill</td><td>분산-기량 관계</td><td>The relationship that indicates whether ensemble spread is statistically consistent with the actual forecast error.</td></tr>
<tr><td>tail risk</td><td>극단 위험</td><td>The risk of rare, high-impact events in the tails of a probability distribution.</td></tr>
<tr><td>tokenization</td><td>토큰화</td><td>The process of partitioning and encoding inputs into the basic units processed by the model.</td></tr>
</tbody>
</table></div>
</figure>

## References

<ol class="paper-refs">
<li id="B1">Alexe, M., and Coauthors, 2024: GraphDOP: Towards skilful data-driven medium-range weather forecasts learnt and initialised directly from observations. arXiv preprint, arXiv:2412.15687, doi: <a href="https://doi.org/10.48550/arXiv.2412.15687">10.48550/arXiv.2412.15687</a>.</li>
<li id="B2">Allen, A., and Coauthors, 2025: End-to-end data-driven weather prediction. Nature, 641, 1172-1179, doi: <a href="https://doi.org/10.1038/s41586-025-08897-0">10.1038/s41586-025-08897-0</a>.</li>
<li id="B3">Antonio, B., K. Strommen, P. Ortega, and H. M. Christensen, 2026: ACE2-NEMO: Coupling an ML atmospheric emulator to a full-depth dynamical ocean model. arXiv preprint, arXiv:2603.28704, doi: <a href="https://doi.org/10.48550/arXiv.2603.28704">10.48550/arXiv.2603.28704</a>.</li>
<li id="B4">Bi, K., L. Xie, H. Zhang, X. Chen, X. Gu, and Q. Tian, 2023: Accurate medium-range global weather forecasting with 3D neural networks. Nature, 619, 533-538, doi: <a href="https://doi.org/10.1038/s41586-023-06185-3">10.1038/s41586-023-06185-3</a>.</li>
<li id="B5">Bodnar, C., and Coauthors, 2025: A foundation model for the Earth system. Nature, 641, 1180-1187, doi: <a href="https://doi.org/10.1038/s41586-025-09005-y">10.1038/s41586-025-09005-y</a>.</li>
<li id="B6">Bonavita, M., 2024: On some limitations of current machine learning weather prediction models. Geophys. Res. Lett., 51, e2023GL107377, doi: <a href="https://doi.org/10.1029/2023GL107377">10.1029/2023GL107377</a>.</li>
<li id="B7">Bonev, B., T. Kurth, C. Hundt, J. Pathak, M. Baust, K. Kashinath, and A. Anandkumar, 2023: Spherical Fourier neural operators: Learning stable dynamics on the sphere. Proceedings of the 40th International Conference on Machine Learning (ICML), PMLR 202:2806-2823, doi: <a href="https://doi.org/10.48550/arXiv.2306.03838">10.48550/arXiv.2306.03838</a>.</li>
<li id="B8">Bommasani, R., and Coauthors, 2021: On the opportunities and risks of foundation models. arXiv preprint, arXiv:2108.07258, doi: <a href="https://doi.org/10.48550/arXiv.2108.07258">10.48550/arXiv.2108.07258</a>.</li>
<li id="B9">Cangialosi, J. P., J. Martinez, B. Reinhart, and P. Papin, 2026: National Hurricane Center Forecast Verification Report: 2025 Hurricane Season. National Hurricane Center, 85 pp [Available online at <a href="https://www.nhc.noaa.gov/verification/pdfs/Verification_2025.pdf">https://www.nhc.noaa.gov/verification/pdfs/Verification_2025.pdf</a>.]</li>
<li id="B10">Chen, K., and Coauthors, 2023b: FengWu: Pushing the skillful global medium-range weather forecast beyond 10 days lead. arXiv preprint, arXiv:2304.02948, doi: <a href="https://doi.org/10.48550/arXiv.2304.02948">10.48550/arXiv.2304.02948</a>.</li>
<li id="B11">Chen, L., X. Zhong, F. Zhang, Y. Cheng, Y. Xu, Y. Qi, and H. Li, 2023a: FuXi: A cascade machine learning forecasting system for 15-day global weather forecast. npj Clim. Atmos. Sci., 6, 190, doi: <a href="https://doi.org/10.1038/s41612-023-00512-1">10.1038/s41612-023-00512-1</a>.</li>
<li id="B12">———, and Coauthors, 2024: A machine learning model that outperforms conventional global subseasonal forecast models (FuXi-S2S). Nat. Commun., 15, 6425, doi: <a href="https://doi.org/10.1038/s41467-024-50714-1">10.1038/s41467-024-50714-1</a>.</li>
<li id="B13">Clark, S. K., O. Watt-Meyer, A. Kwa, J. McGibbon, B. Henn, W. A. Perkins, E. Wu, L. M. Harris, and C. S. Bretherton, 2025: ACE2-SOM: Coupling an ML atmospheric emulator to a slab ocean and learning the sensitivity of climate to changed CO2. J. Geophys. Res. Machine Learning and Computation, 2, e2024JH000575, doi: <a href="https://doi.org/10.1029/2024JH000575">10.1029/2024JH000575</a>.</li>
<li id="B14">Cresswell-Clay, N., B. Liu, D. Durran, Z. Liu, Z. I. Espinosa, R. Moreno, and M. Karlbauer, 2025: A deep learning Earth system model for efficient simulation of the observed climate. AGU Advances, 6, e2025AV001706, doi: <a href="https://doi.org/10.1029/2025AV001706">10.1029/2025AV001706</a>.</li>
<li id="B15">Cui, Y., and Coauthors, 2025: Forecasting the eddying ocean with a deep neural network. Nat. Commun., 16, 2268, doi: <a href="https://doi.org/10.1038/s41467-025-57389-2">10.1038/s41467-025-57389-2</a>.</li>
<li id="B16">ECMWF, 2025a: ECMWF’s AI forecasts become operational. Accessed 11 July 2026, [Available online at <a href="https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ai-forecasts-become-operational">https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ai-forecasts-become-operational</a>].</li>
<li id="B17">———, 2025b: ECMWF’s ensemble AI forecasts become operational. Accessed 11 July 2026, [Available online at <a href="https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational">https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational</a>].</li>
<li id="B18">Eyring, V., S. Bony, G. A. Meehl, C. A. Senior, B. Stevens, R. J. Stouffer, and K. E. Taylor, 2016: Overview of the Coupled Model Intercomparison Project Phase 6 (CMIP6) experimental design and organization. Geosci. Model Dev., 9, 1937-1958, doi: <a href="https://doi.org/10.5194/gmd-9-1937-2016">10.5194/gmd-9-1937-2016</a>.</li>
<li id="B19">Górski, K. M., E. Hivon, A. J. Banday, B. D. Wandelt, F. K. Hansen, M. Reinecke, and M. Bartelmann, 2005: HEALPix: A framework for high-resolution discretization and fast analysis of data distributed on the sphere. Astrophy. J., 622, 759-771, doi: <a href="https://doi.org/10.1086/427976">10.1086/427976</a>.</li>
<li id="B20">Guo, Z., and Coauthors, 2025: Data-driven global ocean modeling for seasonal to decadal prediction. Science Advances, 11, eadu2488, doi: <a href="https://doi.org/10.1126/sciadv.adu2488">10.1126/sciadv.adu2488</a>.</li>
<li id="B21">Hahner, S., and Coauthors, 2026: Representing the surface ocean in ECMWF's data-driven forecasting system AIFS. arXiv preprint, arXiv:2604.25559, doi: <a href="https://doi.org/10.48550/arXiv.2604.25559">10.48550/arXiv.2604.25559</a>.</li>
<li id="B22">Hakim, G. J., and S. Masanam, 2024: Dynamical tests of a deep-learning weather prediction model. Artif. Intell. Earth Syst., 3, e230090, doi: <a href="https://doi.org/10.1175/AIES-D-23-0090.1">10.1175/AIES-D-23-0090.1</a>.</li>
<li id="B23">Hersbach, H., and Coauthors, 2020: The ERA5 global reanalysis. Quart. J. Roy. Meteor. Soc., 146, 1999-2049, doi: <a href="https://doi.org/10.1002/qj.3803">10.1002/qj.3803</a>.</li>
<li id="B24">Hu, E. J., Y. Shen, P. Wallis, Z. Allen-Zhu, Y. Li, S. Wang, L. Wang, and W. Chen, 2021: LoRA: Low-rank adaptation of large language models. arXiv preprint, arXiv:2106.09685, doi: <a href="https://doi.org/10.48550/arXiv.2106.09685">10.48550/arXiv.2106.09685</a>.</li>
<li id="B25">Karlbauer, M., and Coauthors, 2024: Advancing parsimonious deep learning weather prediction using the HEALPix mesh. J. Adv. Model. Earth Syst., 16, e2023MS004021, doi: <a href="https://doi.org/10.1029/2023MS004021">10.1029/2023MS004021</a>.</li>
<li id="B26">Kim, D.-H., and I.-J. Moon, 2025: A new paradigm of artificial neural network learning for atmospheric and oceanic predictions: Physics-informed neural networks and operator learning. Ocean and Polar Research, 47, 1-15, doi: <a href="https://doi.org/10.4217/OPR.2025001">10.4217/OPR.2025001</a>.</li>
<li id="B27">———, ———, and M. Joh, 2025: Recent advances in AI-based atmospheric general circulation models. Atmosphere, 35, 263-276, doi: <a href="https://doi.org/10.14191/Atmos.2025.35.2.263">10.14191/Atmos.2025.35.2.263</a></li>
<li id="B28">Kochkov, D., and Coauthors, 2024: Neural general circulation models for weather and climate. Nature, 632, 1060-1066, doi: <a href="https://doi.org/10.1038/s41586-024-07744-y">10.1038/s41586-024-07744-y</a>.</li>
<li id="B29">Lam, R., and Coauthors, 2023: Learning skillful medium-range global weather forecasting. Science, 382, 1416-1421, doi: <a href="https://doi.org/10.1126/science.adi2336">10.1126/science.adi2336</a>.</li>
<li id="B30">Lang, S., and Coauthors, 2024: AIFS - ECMWF’s data-driven forecasting system. arXiv preprint, arXiv:2406.01465, doi: <a href="https://doi.org/10.48550/arXiv.2406.01465">10.48550/arXiv.2406.01465</a>.</li>
<li id="B31">Nguyen, T., J. Brandstetter, A. Kapoor, J. K. Gupta, and A. Grover, 2023: ClimaX: A foundation model for weather and climate. Proceedings of the 40th International Conference on Machine Learning (ICML), PMLR 202, 25904-25938, doi: <a href="https://doi.org/10.48550/arXiv.2301.10343">10.48550/arXiv.2301.10343</a>.</li>
<li id="B32">Nipen, T. N., and Coauthors, 2026: Regional data-driven weather modeling with a global stretched-grid. Artif. Intell. Earth Syst., 5, 25001, doi: <a href="https://doi.org/10.1175/AIES-D-25-0001.1">10.1175/AIES-D-25-0001.1</a>.</li>
<li id="B33">Pathak, J., and Coauthors, 2022: FourCastNet: A global data-driven high-resolution weather model using adaptive Fourier neural operators. arXiv preprint, arXiv:2202.11214, doi: <a href="https://doi.org/10.48550/arXiv.2202.11214">10.48550/arXiv.2202.11214</a>.</li>
<li id="B34">Price, I., and Coauthors, 2025: Probabilistic weather forecasting with machine learning. Nature, 637, 84-90, doi: <a href="https://doi.org/10.1038/s41586-024-08252-9">10.1038/s41586-024-08252-9</a>.</li>
<li id="B35">Rasp, S., and N. Thuerey, 2021: Data-driven medium-range weather prediction with a Resnet pretrained on climate simulations: A new model for WeatherBench. J. Adv. Model. Earth Syst., 13, e2020MS002405, doi: <a href="https://doi.org/10.1029/2020MS002405">10.1029/2020MS002405</a>.</li>
<li id="B36">———, and Coauthors, 2024: WeatherBench 2: A benchmark for the next generation of data-driven global weather models. J. Adv. Model. Earth Syst., 16, e2023MS004019, doi: <a href="https://doi.org/10.1029/2023MS004019">10.1029/2023MS004019</a>.</li>
<li id="B37">Schmude, J., and Coauthors, 2024: Prithvi WxC: Foundation model for weather and climate. arXiv preprint, arXiv:2409.13598, doi: <a href="https://doi.org/10.48550/arXiv.2409.13598">10.48550/arXiv.2409.13598</a>.</li>
<li id="B38">Verma, Y., M. Heinonen, and V. Garg, 2024: ClimODE: Climate and weather forecasting with physics-informed neural ODEs. Proceedings of the Twelfth International Conference on Learning Representations (ICLR 2024), 1-23, doi: <a href="https://doi.org/10.48550/arXiv.2404.10024">10.48550/arXiv.2404.10024</a>.</li>
<li id="B39">Wang, X., and Coauthors, 2024: XiHe: A data-driven model for global ocean eddy-resolving forecasting. arXiv preprint, arXiv:2402.02995, doi: <a href="https://doi.org/10.48550/arXiv.2402.02995">10.48550/arXiv.2402.02995</a>.</li>
<li id="B40">Watt-Meyer, O., B. Henn, J. McGibbon, S. K. Clark, A. Kwa, W. A. Perkins, E. Wu, L. Harris, and C. S. Bretherton, 2025: ACE2: Accurately learning subseasonal to decadal atmospheric variability and forced responses. npj Clim. Atmos. Sci., 8, 205, doi: <a href="https://doi.org/10.1038/s41612-025-01090-0">10.1038/s41612-025-01090-0</a>.</li>
<li id="B41">Weng, Y. and A. Gori, 2026: Climatological benchmarking of AI-generated tropical cyclones. J. Geophys. Res. Atmos., 131, e2025JD044753, doi: <a href="https://doi.org/10.1029/2025JD044753">10.1029/2025JD044753</a>.</li>
<li id="B42">Wilkinson, M. D., and Coauthors, 2016: The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018, doi: <a href="https://doi.org/10.1038/sdata.2016.18">10.1038/sdata.2016.18</a>.</li>
<li id="B43">Xiao, Y., L. Bai, W. Xue, H. Chen, K. Chen, K. Chen, T. Han, and W. Ouyang, 2024: Towards a self-contained data-driven global weather forecasting framework. Proceedings of the 41st International Conference on Machine Learning (ICML), PMLR 235:54255-54275.</li>
<li id="B44">Yang, N., C. Wang, M. Zhao, Z. Zhao, H. Zheng, B. Zhang, J. Wang, and X. Li, 2024: LangYa: Revolutionizing cross-spatiotemporal ocean forecasting. arXiv preprint, arXiv:2412.18097, doi: <a href="https://doi.org/10.48550/arXiv.2412.18097">10.48550/arXiv.2412.18097</a>.</li>
<li id="B45">Zhang, Z., E. Fischer, J. Zscheischler, and S. Engelke, 2025: Numerical models outperform AI weather forecasts of record-breaking extremes. arXiv preprint, arXiv:2508.15724, doi: <a href="https://doi.org/10.48550/arXiv.2508.15724">10.48550/arXiv.2508.15724</a>.</li>
</ol>

[^1]: 국내에서는 foundation model을 ‘기반 모델’로 옮기기도 한다. 다만 본 논문에서는 ‘자료 기반’, ‘물리 기반’, ‘AI 기반’, ‘관측 기반’, ‘사건 기반’ 등 ‘기반’이 수식어로 빈번히 사용되어 ‘기반 모델’이 일반명사와 혼동될 소지가 크다. 이에 본 논문은 음차 표기인 ‘파운데이션 모델’을 사용하며, 이는 특정 번역어를 배제하려는 것이 아니라 본문 내 용어 충돌을 피하기 위한 선택이다.
