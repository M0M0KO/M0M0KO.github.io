---
layout: single
section: project
collection: projects
category: medical
title: "从多次影像检查中识别变化"
lang: zh-CN
project_key: medical-images
permalink: /projects/multimodal-medical-cn/
translation: /projects/multimodal-medical/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
