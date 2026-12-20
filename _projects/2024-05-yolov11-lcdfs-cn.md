---
layout: single
section: project
collection: projects
category: vision
title: "从目标检测到动作识别"
lang: zh-CN
project_key: pose
permalink: /projects/yolov11-lcdfs-cn/
translation: /projects/yolov11-lcdfs/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
