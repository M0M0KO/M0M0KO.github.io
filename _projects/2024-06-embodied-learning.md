---
layout: single
section: project
collection: projects
category: embodied
title: "Research interest in embodied intelligence and sensorimotor learning"
lang: en
excerpt: "I am interested in how an agent learns a relationship between its actions and the sensory feedback that follows."
project_key: embodied
permalink: /projects/embodied-learning/
translation: /projects/embodied-learning-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
