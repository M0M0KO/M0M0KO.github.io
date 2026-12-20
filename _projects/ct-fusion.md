---
layout: single
section: project
collection: projects
category: medical
title: "Multiphase CT and clinical data"
lang: en
excerpt: "I helped develop a model that combines CT scans acquired at different phases with clinical variables to study prognosis in upper tract urothelial carcinoma."
project_key: ct-fusion
permalink: /projects/ct-fusion/
translation: /projects/ct-fusion-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
