---
title: "신뢰할 수 있는 바다, AI가 만든다: 해양 데이터 품질관리와 AI 전환(AX)"
description: "해양 분야 AI 전환(AX)의 성패는 데이터 품질이 가른다는 관점에서 IHO S-100·IOC IODE·Argo 품질관리·파운데이션 모델·해양 디지털 트윈의 동향을 정리한 글. 국립해양조사원 「해양관측 뉴스레터」 2026년 2분기호에 실린 기고 전문입니다."
summary: "해양 분야 AI 전환(AX)의 성패는 데이터 품질이 가른다는 관점에서 IHO S-100·IOC IODE·Argo 품질관리·파운데이션 모델·해양 디지털 트윈의 동향을 정리한 글. 국립해양조사원 「해양관측 뉴스레터」 2026년 2분기호에 실린 기고 전문입니다."
author: 김동훈, 문일주
tags: [딥러닝, 기상해양, 자료분석]
date: 2026-07-30
slug: "OceanData_AX"
---

해양 데이터 품질관리와 AI 전환(AX)

김동훈 (제주대학교 태풍연구센터 학술연구교수), 문일주 (제주대학교 태풍연구센터 센터장)

> 아래는 다음 기고문의 전문입니다.
>
> **김동훈**, 문일주, 2026: 신뢰할 수 있는 바다, AI가 만든다: 해양 데이터 품질관리와 AI 전환(AX).
> 「해양관측 뉴스레터」 2026년 2분기, 해양수산부 국립해양조사원, 17–20쪽 (최신 해양분야 동향 · 해양분야 정책 및 기술 동향).
> [국회전자도서관 소장 정보](https://dl.nanet.go.kr/search/searchInnerDetail.do?searchType=INNER_SEARCH&resultType=INNER_SEARCH_DETAIL&searchMehtod=L&searchClass=S&controlNo=KINX2026183856&queryText=&prevQueryText=SERL1201400357%3AALL_NI_TOC%3AAND&zone=&fieldText=&prevPubYearFieldText=&languageCode=&synonymYn=&refineSearchYn=&ddcPopSearchYn=&pageNum=&pageSize=&orderBy=&topMainMenuCode=&topSubMenuCode=&totalSize=0&totalSizeByMenu=0&seqNo=&hanjaYn=Y&knowPub=&isdb=&isdbsvc=&tt1=&down=&frgnLangMtrlYn=&targetLangCode=&checkedDbIdList=&baseDbId=&selectedDbIndexIdList=&caller=&asideState=&dpBranch=ALL&journalKind=&degreeDiv=&searchQuery=SERL1201400357)
>
> 2026년 7월 30일 발행. 본문은 발간본을 따랐으며, 국립해양조사원의 허락을 받아 옮겼습니다.
> 발간본에서 빠진 본문 인용 번호와 참고문헌은 저자가 제출한 원고에서 되살렸고,
> 발간본의 명백한 오탈자 한 곳("필수되어")은 원고에 따라 바로잡았습니다.

바다는 더 이상 ‘관측이 어려운 미지의 공간’이 아니다. 인공위성과 해양관측부이, 자율수중무인기(AUV)·무인수상기(USV), 해저 케이블 관측망에 이르기까지 관측 플랫폼이 빠르게 확산되면서 전 세계 해양에서 생산되는 데이터의 양은 해마다 폭발적으로 늘고 있다. 동시에 인공지능(AI)이 과학·산업 전반을 재편하면서, 해양 분야에서도 데이터를 ‘얼마나 많이 모으느냐’에서 ‘얼마나 잘 활용하느냐’로 무게중심이 옮겨가고 있다.

산업계에서는 이러한 변화를 디지털 전환(DX, Digital Transformation)에 빗대어 ‘AX(AI Transformation, AI 전환)’라고 부른다. 업무를 전산화하는 단계를 넘어 AI를 의사결정과 서비스 중심에 두고 조직·산업 전반을 재설계하는 흐름을 가리키며, 해양 분야의 AX는 관측·예보·안전·정책 전 과정에 AI를 내재화하는 것을 목표로 한다.

그러나 분명한 사실이 있다. AI 전환의 성패는 결국 ‘데이터 품질’이 좌우한다는 점이다. 아무리 정교한 AI라도 부정확하거나 일관성 없는 데이터를 학습하면 잘못된 결과를 내놓는다. ‘쓰레기를 넣으면 쓰레기가 나온다(Garbage In, Garbage Out)’는 격언은 AI 시대에 오히려 더 무거워졌다. 그래서 2026년 2분기 뉴스레터의 대주제인 ‘해양 데이터 품질관리’는 AI 전환의 곁가지가 아니라 그 출발점이자 전제조건이다. 본 글은 이러한 문제의식 위에서 해양 데이터에 기반한 AI 전환(AX)을 둘러싼 국내·외 정책·기술 동향과 국내 방향성을 살펴본다.

## 데이터의 바다, 그리고 AI 전환(AX)의 부상

오늘날 해양관측은 자율성·실시간성·정밀성·지능성을 키워드로 진화하고 있다. 유인 관측선 중심이던 체계는 장기 무인 운용이 가능한 자율 플랫폼으로 전환되었고, 센서는 소형화·저가화되어 다양한 플랫폼에 손쉽게 탑재된다. 그 결과 수온·염분·해류·파고·해수면·해양기상은 물론 생태·화학 정보까지, 시공간 해상도가 비약적으로 높아진 데이터가 준실시간으로 축적되고 있다.

이렇게 쌓인 ‘해양 빅데이터’는 AI와 결합하며 새로운 가치를 만든다. 과거 경험과 수치모델에 의존하던 해양예보는 방대한 관측 데이터의 시공간 패턴을 학습한 AI의 보조로 정확도를 높이고 있으며, 항로 최적화·해양사고 예측·연안재해 대응·수산자원 관리로 응용이 넓어지고 있다. 주목할 점은 AX가 ‘더 많은 데이터’가 아니라 ‘더 좋은 데이터’를 요구한다는 사실이다. 데이터의 양이 임계점을 넘어선 지금, 경쟁력을 가르는 변수는 수집량이 아니라 신뢰할 수 있는 데이터를 일관된 표준으로 정제·관리·공유하는 능력으로 이동하고 있다.

## 왜 ‘데이터 품질’이 AI 전환의 전제조건인가

데이터 품질은 단일 개념이 아니라 여러 차원으로 구성된다. 일반적으로 정확성·완전성·일관성·적시성·상호운용성·추적가능성이 핵심 축으로 꼽히며, AI 모델은 각 차원에 민감하게 반응한다. 센서 편차로 인한 계통오차는 예측 모델에 편향을 학습시키고, 표준이 제각각인 데이터는 통합 분석 자체를 가로막는다.

<figure id="T1" class="paper-table">
<figcaption><strong>표 1.</strong> 해양 데이터 품질의 주요 차원과 AI 전환에 미치는 영향</figcaption>
<div class="paper-table__scroll"><table>
<thead><tr><th>품질 차원</th><th>의미</th><th>AI 전환에 미치는 영향</th></tr></thead>
<tbody>
<tr><td>정확성</td><td>관측값이 실제값에 얼마나 근접한가</td><td>예측 편향·오차 누적</td></tr>
<tr><td>완전성</td><td>결측·누락이 최소화되어 있는가</td><td>학습 데이터 왜곡</td></tr>
<tr><td>일관성</td><td>시점·기관 간 정의·단위가 통일되어 있는가</td><td>통합·비교 분석 저해</td></tr>
<tr><td>상호운용성</td><td>표준·형식이 호환되어 교환 가능한가</td><td>데이터 융합 불가</td></tr>
<tr><td>추적가능성</td><td>출처·처리이력(메타데이터)이 남아 있는가</td><td>재현성·신뢰성 저하</td></tr>
</tbody>
</table></div>
</figure>

국제 데이터 관리 원칙인 FAIR(Findable·Accessible·Interoperable·Reusable) 역시 본질적으로 품질 원칙이다. 찾을 수 있고, 접근할 수 있으며, 서로 연결되고, 재사용할 수 있는 데이터가 비로소 AI가 학습하고 활용할 수 있기 때문이다. 결국 데이터 품질관리는 AX의 사전 작업이 아니라 그 성능을 결정짓는 인프라 그 자체다.

## 국내·외 정책 동향

### ① 국제 : 표준화와 개방을 향한 흐름

국제수로기구(IHO)는 차세대 해양정보 표준인 S-100(범용 수로 데이터 모델)으로 데이터 품질·상호운용성의 새 기준을 제시한다. S-100은 ISO 19100 지리정보 표준 계열에 기반하며 기존 S-57을 대체한다.<sup><a href="#R1">&#91;1&#93;</a></sup> 특히 2026년 1월부터 S-100 기반 항해정보 제품이 단계적으로 도입되어 기존·신표준을 함께 쓰는 ‘이중 운용기간’이 시작되며, S-101(전자해도)·S-102(수심)·S-104(수위)·S-111(표층해류) 등이 표준화된 형식으로 제공되어 데이터의 정확성·일관성·교환성을 끌어올린다.<sup><a href="#R2">&#91;2&#93;</a></sup>

유네스코 정부간해양학위원회(IOC)의 국제해양자료정보교환(IODE) 프로그램은 전 세계 100여 개 국가해양자료센터(NODC) 등으로 구성된 글로벌 네트워크를 운영하며, FAIR 원칙에 입각한 품질관리를 선도한다.<sup><a href="#R3">&#91;3&#93;</a></sup> 자료센터의 절차, 문서, 검증 체계를 규정한 ‘품질관리체계(QMF)’를 운영하고,<sup><a href="#R4">&#91;4&#93;</a></sup> 2023년 개정된 IOC 데이터 정책은 회원국의 데이터 및 메타데이터를 적시에 무료로 제약없이 공유하도록 권고한다.<sup><a href="#R5">&#91;5&#93;</a></sup> 표준화(기술적 토대)와 개방, 공유(제도적 토대)가 한 방향으로 나아가고 있는 것이다.

### ② 국내 : 해양수산 디지털 전환과 데이터 기반 구축

국내에서도 데이터 기반 행정과 디지털 전환이 정책의 큰 축이다. 해양수산부는 ‘해양수산 스마트화 추진전략’을 통해 스마트 양식, AI 옵서버, 스마트 항만 등 디지털 전환을 추진해 왔고, 공공·민간 데이터를 통합하는 ‘해양수산 데이터댐’과 해양수산부 공동활용체계(해양수산 데이터 포털)를 구축·운영해 데이터 유통 생태계를 넓혀 왔다.<sup><a href="#R11">&#91;11&#93;</a>,<a href="#R14">&#91;14&#93;</a></sup> 데이터의 ‘양’에서 ‘질’과 ‘활용’으로 정책 무게중심이 이동하고 있는 셈이다.

이 흐름의 중심에 국립해양조사원이 있다. 조사원은 전 해역에 걸친 국가해양관측망을 운영하며 조위, 수온, 염분, 파랑, 해수유동, 해양기상을 실시간 수집하고, 시설물 유지관리·장비 성능검사와 더불어 해양조사 자료의 정확도와 신뢰도 확보를 위한 품질관리를 수행한다.<sup><a href="#R12">&#91;12&#93;</a></sup> 수집 및 분석된 자료는 ‘바다누리 해양정보 서비스’를 통해 국민과 산업계에 개방된다. 이처럼 관측, 품질관리, 정보서비스를 아우르는 국립해양조사원은 ‘데이터 품질관리’와 ‘AI 전환’을 잇는 핵심 기관이다. 한편 국가 차원의 해양 데이터 관리는 여러 기관이 분담하고 있다. 일례로 국립해양조사원과는 별개의 기관인 국립수산과학원은 우리나라의 IOC/IODE 국가해양자료센터(NODC)인 한국해양자료센터(KODC)를 운영한다.<sup><a href="#R13">&#91;13&#93;</a></sup>

<figure id="F1" class="paper-figure">
<img src="/images/OceanData_AX/fig01.webp" alt="그림 1. 데이터 품질관리에서 AI 전환(AX)까지의 정책·기술 지형" loading="lazy">
<figcaption><strong>그림 1.</strong> From data quality management to AI transformation (AX): policy &amp; technology landscape</figcaption>
</figure>

## 데이터 품질관리 기술 동향

데이터 품질관리(QC)는 더 이상 사람이 일일이 점검하는 사후 작업이 아니다. 관측 데이터가 폭증하면서 표준화된 절차에 따라 자동으로 검증, 플래깅, 보정하는 체계가 필수가 되었고, 국제 사회는 이미 그 모범사례를 축적해 왔다.

대표적 사례가 전지구 실시간 해양관측 프로그램 아르고(Argo)다. 전 세계 바다의 수천 대 자동 프로파일링 플로트가 수온, 염분 등을 관측하는데, 아르고는 두 단계의 품질관리를 운영한다. 관측 후 약 12\~24시간 내에 표준 자동 검사로 오류를 걸러내는 ‘실시간 QC’, 그리고 약 6개월\~1년 뒤 전문가가 통계 기법(OWC 방법 등)으로 센서 편차까지 정밀 보정하는 ‘지연모드 QC’다. 검증 데이터는 프랑스 브레스트와 미국 몬터레이의 두 글로벌 자료센터(GDAC)에서 전 세계에 개방된다. ‘빠른 제공’과 ‘높은 정확도’라는 상충 요구를 단계적 품질관리로 양립시킨, 데이터 거버넌스의 교과서적 모델이다.<sup><a href="#R6">&#91;6&#93;</a></sup>

<figure id="T2" class="paper-table">
<figcaption><strong>표 2.</strong> 아르고(Argo)의 2단계 품질관리 체계</figcaption>
<div class="paper-table__scroll"><table>
<thead><tr><th>단계</th><th>시점</th><th>주요 내용</th></tr></thead>
<tbody>
<tr><td>실시간 QC</td><td>약 12&#126;24시간 내</td><td>표준 자동 검사로 명백한 오류 탐지·플래깅, 신속 제공 우선</td></tr>
<tr><td>지연모드 QC</td><td>약 6개월&#126;1년 후</td><td>전문가가 통계 기법으로 센서 드리프트·계통오차까지 정밀 보정, 최고 정확도 확보</td></tr>
</tbody>
</table></div>
</figure>

## AI 전환(AX) 기술 동향 : 품질관리와 AI의 두 방향

해양 데이터 품질관리와 AI는 상호 보완하는 두 방향의 관계다. 하나는 ‘품질관리를 위한 AI(AI for Quality)’, 다른 하나는 ‘AI를 위한 품질(Quality for AI)’이다.

### ① 품질관리를 위한 AI

AI는 사람이 처리하기 힘든 대규모 데이터의 품질관리를 자동화 및 고도화한다. 머신러닝과 딥러닝 기반 이상치 탐지는 단순 범위 검사로는 잡기 어려운 미묘한 이상 신호를 식별하고, 결측 구간을 시공간 패턴으로 추정해 보정하며, 노이즈가 섞인 데이터를 재구성한다. 원격탐사, 스마트 센서, 자율 관측 플랫폼(AUV/ROV) 데이터에 AI를 결합해 자동 정제하는 흐름은 이미 국제적으로 확산되고 있는 AX의 가장 실용적인 적용 분야다.

### ② AI를 위한 품질 – 파운데이션 모델 시대의 데이터 거버넌스

반대로 AI는 양질의 데이터를 ‘연료’로 요구한다. 최근 지구과학에서는 거대한 데이터로 사전 학습한 뒤 다양한 과제에 적용하는 ‘파운데이션 모델’이 부상하고 있다. 2025년 네이처(Nature)에 발표된 마이크로소프트의 ‘오로라(Aurora)’는 100만 시간이 넘는 지구과학 데이터로 학습해 유럽중기예보센터(ECMWF)의 수치예보(IFS)와 기존 AI(GraphCast) 대비 91% 이상 항목에서 더 나은 성능을 보였고, 해파, 대기질, 열대저기압 예측으로 확장되었다.<sup><a href="#R7">&#91;7&#93;</a>,<a href="#R8">&#91;8&#93;</a></sup> 이런 모델의 성능은 학습 데이터의 품질 및 표준화 수준에 직결된다. ‘잘 관리된 데이터’를 보유한 기관이 곧 AI 경쟁력을 갖는 것이다.

### ③ 디지털 트윈 – 품질관리와 AI가 수렴하는 지점

두 흐름이 가장 종합적으로 결합하는 무대가 해양 디지털 트윈(Digital Twin of the Ocean)이다. 유럽연합은 코페르니쿠스 해양서비스, EMODnet 등 표준화된 데이터를 토대로 ‘유럽 해양 디지털 트윈(EDITO)’을 구축했고(2022\~2025년 기반 구축, 2025\~2028년 운영),<sup><a href="#R9">&#91;9&#93;</a></sup> 이는 EU 지구 디지털 트윈 ‘데스티네이션 어스(Destination Earth)’와 호환되도록 설계되었다.<sup><a href="#R10">&#91;10&#93;</a></sup> 디지털 트윈은 위성, 센서 데이터와 시뮬레이션, AI로 바다의 과거, 현재, 미래를 재현하며, 그 정밀도는 결국 입력 데이터의 품질과 상호운용성에 달려 있다. 국내에서도 항만 및 연안의 디지털 트윈이 추진되고 있어 ‘품질관리 기반 위의 AI 전환’이라는 방향성은 동일하다.

<figure id="T3" class="paper-table">
<figcaption><strong>표 3.</strong> 해양 분야 AI 전환(AX)의 주요 적용 영역</figcaption>
<div class="paper-table__scroll"><table>
<thead><tr><th>적용 영역</th><th>AI 전환(AX) 활용 예시</th></tr></thead>
<tbody>
<tr><td>데이터 품질관리</td><td>ML 기반 이상치 탐지, 결측 보정, 노이즈 데이터 재구성, 자동 플래깅</td></tr>
<tr><td>해양 예측</td><td>파운데이션 모델(예: Aurora)·딥러닝 기반 수온, 해류, 해파, 해빙 예측</td></tr>
<tr><td>관측·탐지</td><td>위성·음향·영상 데이터 분석을 통한 해양현상, 생물, 미세플라스틱 탐지</td></tr>
<tr><td>통합 플랫폼</td><td>디지털 트윈(EDITO 등) 기반 시나리오 시뮬레이션 및 정책 의사결정 지원</td></tr>
</tbody>
</table></div>
</figure>

## 시사점과 국내 방향성 제언

지금까지의 동향은 하나로 수렴한다. AI 전환(AX)은 화려한 알고리즘이 아니라 신뢰할 수 있는 데이터라는 토대 위에서만 작동한다는 것이다. 국제표준(IHO S-100)과 글로벌 거버넌스(IOC IODE), 모범적 품질관리(Argo), 파운데이션 모델과 디지털 트윈의 부상은 모두 ‘품질관리가 곧 AI 경쟁력’임을 가리킨다. 종합 해양정보기관인 국립해양조사원에 주는 시사점은 세 가지다.

**첫째, 표준화와 상호운용성이다.**
S-100 등 국제표준에 선제적으로 정합한 데이터 체계를 갖추고, 기관 간·국가 간 데이터를 막힘없이 융합할 메타데이터 및 형식 표준을 정비해야 한다.

**둘째, 자동화·지능화된 품질관리다.**
데이터 폭증에 대응해 아르고와 같은 단계적·자동화 품질관리 절차를 정착시키고, 그 위에 AI 기반 이상치 탐지·결측 보정을 도입해 품질관리 자체를 지능화해야 한다.

**셋째, 데이터 거버넌스 개방과 인력이다.**
FAIR 원칙에 따라 데이터를 개방 및 공유해 산학연 활용 생태계를 넓히고, 품질관리와 AI를 함께 다룰 융합 인력과 컴퓨팅 인프라를 확보해야 한다. 거버넌스가 갖춰질 때 비로소 파운데이션 모델과 디지털 트윈 같은 차세대 AI가 실질적 성과로 이어진다. ‘신뢰할 수 있는 바다’는 정확하고 일관된 데이터에서 시작되며, 그 위에서 AI는 더 안전하고 똑똑한 바다를 만들 것이다. 데이터 품질관리와 AI 전환(AX)을 하나의 연속된 여정으로 보는 관점이 해양강국으로 가는 출발점이다.

## 참고문헌

1. <span id="R1"></span>국제수로기구(IHO), S-100 Universal Hydrographic Data Model. <https://iho.int/en/s-100-universal-hydrographic-data-model>
2. <span id="R2"></span>ADMIRALTY(UKHO), S-100 timelines explained. <https://www.admiralty.co.uk/news/s-100-timelines-explained>
3. <span id="R3"></span>IOC/UNESCO IODE. <https://iode.org/>
4. <span id="R4"></span>IODE, Quality Management Framework for NODCs (UNESCO). <https://unesdoc.unesco.org/ark:/48223/pf0000371181>
5. <span id="R5"></span>IOC Data Policy and Terms of Use (2023). <https://iode.org/resources/ioc-data-policy-and-terms-of-use-2023/>
6. <span id="R6"></span>Argo Data System (실시간/지연모드 품질관리·GDAC). <https://argo.ucsd.edu/organization/argo-data-system/>
7. <span id="R7"></span>Bodnar et al., A foundation model for the Earth system, *Nature* (2025). <https://www.nature.com/articles/s41586-025-09005-y>
8. <span id="R8"></span>Microsoft, Aurora AI foundation model goes beyond weather forecasting. <https://news.microsoft.com/source/features/ai/microsofts-aurora-ai-foundation-model-goes-beyond-weather-forecasting/>
9. <span id="R9"></span>European Commission, European Digital Twin Ocean (EDITO). <https://research-and-innovation.ec.europa.eu/funding/funding-opportunities/funding-programmes-and-open-calls/horizon-europe/eu-missions-horizon-europe/restore-our-ocean-and-waters/european-digital-twin-ocean_en>
10. <span id="R10"></span>European Commission, Destination Earth (DestinE). <https://digital-strategy.ec.europa.eu/en/policies/destination-earth>
11. <span id="R11"></span>해양수산부, 해양수산 스마트화 추진전략 2.0 (보도자료). <https://www.mof.go.kr/doc/ko/selectDoc.do?docSeq=44910&menuSeq=971&bbsSeq=10>
12. <span id="R12"></span>국립해양조사원, 주요업무(국가해양관측망·품질관리). <https://www.khoa.go.kr/kcom/cnt/selectContentsPage.do?cntId=25401000>
13. <span id="R13"></span>한국해양자료센터(KODC): 국립수산과학원 운영, 우리나라 IOC/IODE 국가해양자료센터(NODC). <https://www.nifs.go.kr/kodc/>
14. <span id="R14"></span>해양수산부 공동활용체계(해양수산 데이터 포털). <https://www.vadahub.go.kr/>
