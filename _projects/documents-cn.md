---
layout: single
section: project
collection: projects
category: engineering
title: "文档审查与多智能体协作"
lang: zh-CN
project_key: documents
permalink: /projects/documents-cn/
translation: /projects/documents/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
