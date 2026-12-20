---
layout: single
section: project
collection: projects
category: medical
title: "Multiphase CT and clinical data"
lang: en
project_key: ct-fusion
permalink: /projects/ct-fusion/
translation: /projects/ct-fusion-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
