---
layout: single
section: project
collection: projects
category: engineering
title: "Disorders of Consciousness Care Platform"
lang: en
excerpt: "I built a bilingual prototype to show how families, volunteers and staff coordinate care tasks."
project_key: care-platform
permalink: /projects/care-platform/
translation: /projects/care-platform-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
