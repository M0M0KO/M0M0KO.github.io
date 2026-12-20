---
layout: single
section: project
collection: projects
category: engineering
title: "Porting object detection to Ascend processors"
lang: en
project_key: accelerator
permalink: /projects/accelerator/
translation: /projects/accelerator-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
