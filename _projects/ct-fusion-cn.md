---
layout: single
section: project
collection: projects
category: medical
title: "多期 CT 影像与临床数据融合"
lang: zh-CN
excerpt: "我参与上尿路尿路上皮癌预后研究，将不同期相的 CT 图像与临床变量合并建模。"
project_key: ct-fusion
permalink: /projects/ct-fusion-cn/
translation: /projects/ct-fusion/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
