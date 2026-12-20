---
layout: single
section: project
collection: projects
category: engineering
title: "Document review and multi-agent workflows"
lang: en
excerpt: "During my internship, I helped build a workflow for previewing documents, recognizing text and reviewing extracted passages."
project_key: documents
permalink: /projects/documents/
translation: /projects/documents-cn/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
