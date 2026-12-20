---
layout: single
section: project
collection: projects
category: medical
title: "Multiphase CT and clinical data"
lang: en
excerpt: "I provided technical support for a study combining multiphase CT and clinical data to predict prognosis in upper tract urothelial carcinoma."
project_key: ct-fusion
permalink: /projects/ct-fusion/
translation: /projects/ct-fusion-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
