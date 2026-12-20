---
layout: single
section: project
collection: projects
category: engineering
title: "Porting object detection to Ascend processors"
lang: en
excerpt: "I ported a YOLOv8 training and inference workflow from CUDA to Ascend processors."
project_key: accelerator
permalink: /projects/accelerator/
translation: /projects/accelerator-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
