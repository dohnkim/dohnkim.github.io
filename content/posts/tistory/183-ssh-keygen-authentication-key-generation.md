---
title: "ssh-keygen - authentication key generation"
author: 김동훈
date: 2005-03-17T18:17:00+09:00
tags: [개발환경]
slug: "ssh-keygen-authentication-key-generation"
aliases: ["/183/", "/entry/ssh-keygen-authentication-key-generation/"]
draft: true
tistory_id: 183
---

Client side :  
  
% ssh-keygen -t rsa  
[enter]  
[enter]  
[enter]  
% cat << END > ~/.ssh/config  
Protocol 1,2  
END  
  
  
Server side :  
  
\# Copy and paste ~/.ssh/identity.pub on client  
\# to ~/.ssh/authorized_keys on server  
\# /etc/sshd_config 에 다음의 항이 선택되어져 있는지 확인  
PubkeyAuthentication yes  
AuthorizedKeysFile .ssh/authorized_keys
