---
layout: single
section: project
collection: projects
category: data
title: "基于健康调查的自报心脏病史分类"
lang: zh-CN
excerpt: "我使用美国 CDC 的 BRFSS 调查数据，分析健康指标与自报心脏病史之间的关系。"
project_key: heart-disease
permalink: /projects/heart-disease-cn/
translation: /projects/heart-disease/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
