---
title: "[테터툴즈] Link창과 카테고리창을 열어놓고 싶을 때..."
author: 김동훈
date: 2006-04-30T20:20:14+09:00
tags: [서버]
slug: "테터툴즈-Link창과-카테고리창을-열어놓고-싶을-때"
aliases: ["/61/", "/entry/테터툴즈-Link창과-카테고리창을-열어놓고-싶을-때/"]
draft: true
tistory_id: 61
---

--------------------- [방법1]  
원본 : [here](http://www.tattertools.com/bbs/view.php?id=qna&page=8&sn1=&divpage=1&sn=off&ss=on&sc=on&select_arrange=headnum&desc=asc&no=2582)  
  
카테고리는   
<body>  
를  
<body onload="expandTree()">  
로 바꿔주시고..  
  
링크는  
<div id="clinks" style="display:none;">  
부분을 찾아서  
<div id="clinks">  
로 바꿔주세요.  
  
----------------------- [방법2]  
원본 : [here](http://www.tattertools.com/bbs/view.php?id=qna&page=13&sn1=&divpage=1&sn=off&ss=on&sc=on&select_arrange=headnum&desc=asc&no=2491)  
[##_category_##]  
를  
[##_category_list_##]  
로 변경해보세요.
