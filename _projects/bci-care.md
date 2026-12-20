---
layout: single
section: project
collection: projects
category: medical
title: "A non-invasive BCI prototype for rehabilitation"
lang: en
project_key: bci-care
permalink: /projects/bci-care/
translation: /projects/bci-care-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
