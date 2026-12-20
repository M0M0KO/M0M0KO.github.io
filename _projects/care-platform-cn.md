---
layout: single
section: project
collection: projects
category: engineering
title: "意识障碍照护平台"
lang: zh-CN
excerpt: "我开发了中英文交互原型，演示家属、志愿者和工作人员如何协作处理照护任务。"
project_key: care-platform
permalink: /projects/care-platform-cn/
translation: /projects/care-platform/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
