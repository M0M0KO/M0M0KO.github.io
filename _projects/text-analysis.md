---
layout: single
section: project
collection: projects
category: data
title: "Sentiment and spam classification"
lang: en
excerpt: "I classified airline feedback as positive, negative or neutral and worked on a separate spam detection task."
project_key: text-analysis
permalink: /projects/text-analysis/
translation: /projects/text-analysis-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
