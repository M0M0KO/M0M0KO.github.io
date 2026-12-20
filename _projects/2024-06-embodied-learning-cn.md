---
layout: single
section: project
collection: projects
category: embodied
title: "研究兴趣 · 具身智能与感觉运动学习"
lang: zh-CN
excerpt: "我关注智能体如何从自己的动作和随后的感觉反馈中学习。"
project_key: embodied
permalink: /projects/embodied-learning-cn/
translation: /projects/embodied-learning/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
