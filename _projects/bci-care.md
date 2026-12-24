---
layout: single
section: project
collection: projects
category: medical
title: "A non-invasive BCI for rehabilitation and care"
lang: en
excerpt: "I served as the Jiannaoqiao team’s contact and was listed first among its student members. I helped develop a non-invasive BCI prototype that won third prize in the functional rehabilitation and intelligent care finals of the 2026 Global Brain–Computer Interface × Healthcare Security Innovation Competition."
project_key: bci-care
permalink: /projects/bci-care/
translation: /projects/bci-care-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
