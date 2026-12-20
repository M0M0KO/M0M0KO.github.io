---
layout: single
section: project
collection: projects
category: medical
title: "从多次影像检查中识别变化"
lang: zh-CN
excerpt: "硕士期间，我研究如何从医学影像中区分随时间发生的变化与个体之间的解剖差异。"
project_key: medical-images
permalink: /projects/multimodal-medical-cn/
translation: /projects/multimodal-medical/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
