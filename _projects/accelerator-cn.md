---
layout: single
section: project
collection: projects
category: engineering
title: "目标检测模型的跨硬件迁移"
lang: zh-CN
project_key: accelerator
permalink: /projects/accelerator-cn/
translation: /projects/accelerator/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
