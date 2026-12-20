---
layout: single
section: project
collection: projects
category: data
title: "Sentiment and spam classification"
lang: en
project_key: text-analysis
permalink: /projects/text-analysis/
translation: /projects/text-analysis-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
