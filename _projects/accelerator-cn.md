---
layout: single
section: project
collection: projects
category: engineering
title: "目标检测模型的跨硬件迁移"
lang: zh-CN
excerpt: "我把基于 CUDA 的 YOLOv8 训练与推理流程迁移到昇腾处理器上。"
project_key: accelerator
permalink: /projects/accelerator-cn/
translation: /projects/accelerator/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
