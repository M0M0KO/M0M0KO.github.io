---
layout: single
section: project
collection: projects
category: medical
title: "康复与照护场景中的非侵入式脑机接口"
lang: zh-CN
excerpt: "我担任健脑桥团队联系人（学生成员排名第一），参与非侵入式脑机接口原型的设计与开发。团队获 2026 年全球脑机接口 × 医保创新场景大赛功能康复与智能照护赛道决赛三等奖。"
project_key: bci-care
permalink: /projects/bci-care-cn/
translation: /projects/bci-care/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
