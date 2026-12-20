---
layout: single
section: project
collection: projects
category: data
title: "Health survey classification"
lang: en
project_key: heart-disease
permalink: /projects/heart-disease/
translation: /projects/heart-disease-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
