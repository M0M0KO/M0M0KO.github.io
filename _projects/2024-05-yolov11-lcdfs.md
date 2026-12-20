---
layout: single
section: project
collection: projects
category: vision
title: "From object detection to gesture recognition"
lang: en
excerpt: "I led four other students in testing attention modules in YOLO. For my undergraduate thesis, I combined object detection with pose tracking to recognize smoking gestures in video."
project_key: pose
permalink: /projects/yolov11-lcdfs/
translation: /projects/yolov11-lcdfs-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
