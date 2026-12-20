---
layout: single
section: project
collection: projects
category: data
title: "健康调查数据分类"
lang: zh-CN
project_key: heart-disease
permalink: /projects/heart-disease-cn/
translation: /projects/heart-disease/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
