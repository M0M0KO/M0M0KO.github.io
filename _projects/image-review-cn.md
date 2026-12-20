---
layout: single
section: project
collection: projects
category: engineering
title: "科研文档与图像审阅"
lang: zh-CN
excerpt: "我参与开发科研文档审阅工具，从 PDF 中提取图片并保留所在页码，方便审阅人回到原文核对疑似重复的区域。"
project_key: image-review
permalink: /projects/image-review-cn/
translation: /projects/image-review/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
