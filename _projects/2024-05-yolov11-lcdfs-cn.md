---
layout: single
section: project
collection: projects
category: vision
title: "从目标检测到动作识别"
lang: zh-CN
excerpt: "我带领另外四名同学在 YOLO 中测试注意力模块。本科毕业设计中，我又把目标检测与人体姿态跟踪结合起来，识别视频中的吸烟动作。"
project_key: pose
permalink: /projects/yolov11-lcdfs-cn/
translation: /projects/yolov11-lcdfs/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
