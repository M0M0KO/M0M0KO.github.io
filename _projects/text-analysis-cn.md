---
layout: single
section: project
collection: projects
category: data
title: "评论情感分析与垃圾信息识别"
lang: zh-CN
excerpt: "我将航空服务评论分为正面、负面和中性三类，另做了社交媒体垃圾信息识别。"
project_key: text-analysis
permalink: /projects/text-analysis-cn/
translation: /projects/text-analysis/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
