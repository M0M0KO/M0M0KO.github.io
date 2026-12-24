---
layout: single
section: project
collection: projects
category: engineering
title: "文档审查与多智能体协作"
lang: zh-CN
excerpt: "实习期间，我参与开发文档审查系统和多智能体协作工具，负责文档解析、条款提取，并参与任务拆分与执行流程设计。"
project_key: documents
permalink: /projects/documents-cn/
translation: /projects/documents/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
