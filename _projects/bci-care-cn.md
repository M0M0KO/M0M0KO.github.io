---
layout: single
section: project
collection: projects
category: medical
title: "康复与照护场景中的非侵入式脑机接口"
lang: zh-CN
excerpt: "我参与健脑桥团队的非侵入式脑机接口原型设计，面向 2026 年全球脑机接口 × 医保创新场景大赛的功能康复与智能照护赛道。"
project_key: bci-care
permalink: /projects/bci-care-cn/
translation: /projects/bci-care/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
