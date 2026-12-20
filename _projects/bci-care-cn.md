---
layout: single
section: project
collection: projects
category: medical
title: "康复与照护场景中的非侵入式脑机接口"
lang: zh-CN
project_key: bci-care
permalink: /projects/bci-care-cn/
translation: /projects/bci-care/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
