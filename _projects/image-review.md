---
layout: single
section: project
collection: projects
category: engineering
title: "Reviewing figures in scientific documents"
lang: en
project_key: image-review
permalink: /projects/image-review/
translation: /projects/image-review-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
