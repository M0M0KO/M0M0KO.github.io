---
layout: single
section: project
collection: projects
category: embodied
title: "具身智能与感觉运动学习"
lang: zh-CN
project_key: embodied
permalink: /projects/embodied-learning-cn/
translation: /projects/embodied-learning/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
