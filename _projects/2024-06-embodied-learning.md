---
layout: single
section: project
collection: projects
category: embodied
title: "Embodied intelligence and sensorimotor learning"
lang: en
project_key: embodied
permalink: /projects/embodied-learning/
translation: /projects/embodied-learning-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
