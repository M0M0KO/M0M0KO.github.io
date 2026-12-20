---
layout: single
section: project
collection: projects
category: engineering
title: "文档审查与多智能体协作"
lang: zh-CN
excerpt: "实习期间，我参与开发文档预览、OCR 文字识别、信息提取与人工审阅流程。"
project_key: documents
permalink: /projects/documents-cn/
translation: /projects/documents/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
