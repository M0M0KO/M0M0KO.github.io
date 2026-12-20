---
layout: single
section: project
collection: projects
category: medical
title: "Learning from scans taken over time"
lang: en
excerpt: "My MSc research asked how to separate changes over time from anatomical differences between people in medical images."
project_key: medical-images
permalink: /projects/multimodal-medical/
translation: /projects/multimodal-medical-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
