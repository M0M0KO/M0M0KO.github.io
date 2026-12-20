---
layout: single
section: project
collection: projects
category: vision
title: "Object detection in medical images"
lang: en
excerpt: "I compared variants of YOLOv8 for locating diabetic foot ulcers in photographs."
project_key: detection
permalink: /projects/medical-detection/
translation: /projects/medical-detection-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
