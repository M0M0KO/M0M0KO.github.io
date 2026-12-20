---
layout: single
section: project
collection: projects
category: medical
title: "多期 CT 影像与临床数据融合"
lang: zh-CN
excerpt: "我为上尿路尿路上皮癌预后研究提供技术支持，参与多期 CT 影像与临床变量的融合建模。"
project_key: ct-fusion
permalink: /projects/ct-fusion-cn/
translation: /projects/ct-fusion/
---

{% include academic/context.html %}
{% assign item = profile.projects | where: "id", page.project_key | first %}
{% include academic/project.html %}
