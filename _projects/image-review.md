---
layout: single
section: project
collection: projects
category: engineering
title: "Reviewing figures in scientific documents"
lang: en
excerpt: "I worked on tools for finding potentially duplicated image regions in research documents and tracing them back to their source pages."
project_key: image-review
permalink: /projects/image-review/
translation: /projects/image-review-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
