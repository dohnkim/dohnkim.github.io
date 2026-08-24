---
title: "ssh tunneling"
author: 김동훈
date: 2005-03-17T18:16:00+09:00
tags: [개발환경]
slug: "ssh-tunneling"
aliases: ["/182/", "/entry/ssh-tunneling/"]
draft: true
tistory_id: 182
---

만약 방화벽이 설치되어 있는 회사에서 집의 컴으로 원격데스크탑을 이용하고자 할때  
회사의 컴에서 다음을 실행 후 원격데스크탑 실행 :  
  
%ssh -g -N -L 포트번호:abc.com:포트번호 id@abc.com  
  
만약, ssh가 사용하는 22번 포트가 막혀 있을 경우에는  
abc.com의 sshd의 포트를 뚫려 있는 포트로 바꾸고  
클라이언트 쪽에서는 "ssh -p 포트번호"로 접근하면 된다.
