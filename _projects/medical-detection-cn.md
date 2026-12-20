---
layout: single
section: project
collection: projects
category: vision
title: "医学图像中的目标检测"
lang: zh-CN
excerpt: "我比较了不同的 YOLOv8 模型在照片中定位糖尿病足溃疡的表现。"
project_key: detection
permalink: /projects/medical-detection-cn/
translation: /projects/medical-detection/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
