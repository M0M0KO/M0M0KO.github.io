---
layout: single
section: project
collection: projects
category: data
title: "纽约短租价格的空间分布与预测"
lang: zh-CN
excerpt: "我用 GeoPandas 绘制纽约市约 4.9 万条 Airbnb 房源的分布图，比较不同街区和房型的价格。"
project_key: nyc-housing
permalink: /projects/airbnb-price-analysis-cn/
translation: /projects/airbnb-price-analysis/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
