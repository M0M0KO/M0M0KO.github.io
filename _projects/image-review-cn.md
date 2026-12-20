---
layout: single
section: project
collection: projects
category: engineering
title: "科研文档与图像审阅"
lang: zh-CN
project_key: image-review
permalink: /projects/image-review-cn/
translation: /projects/image-review/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
