---
layout: single
section: project
collection: projects
category: engineering
title: "Document review and multi-agent workflows"
lang: en
excerpt: "During my internship, I helped build tools for document review and multi-agent coordination, from extracting clauses to scheduling tasks and tracking their progress."
project_key: documents
permalink: /projects/documents/
translation: /projects/documents-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
