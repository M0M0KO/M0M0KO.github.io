---
layout: single
section: project
collection: projects
category: data
title: "Classifying self-reported heart disease"
lang: en
excerpt: "I used the CDC’s BRFSS survey to explore the relationship between health indicators and self-reported heart disease."
project_key: heart-disease
permalink: /projects/heart-disease/
translation: /projects/heart-disease-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
