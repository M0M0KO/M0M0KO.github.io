---
layout: single
section: project
collection: projects
category: data
title: "纽约短租价格的空间分布与预测"
lang: zh-CN
project_key: nyc-housing
permalink: /projects/airbnb-price-analysis-cn/
translation: /projects/airbnb-price-analysis/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
