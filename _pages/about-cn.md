---
permalink: /cn/
title: ""
description: "严佳涛，杭州师范大学基础医学院生物学博士研究生（神经生物学方向），研究意识障碍、计算神经科学与脑机接口。"
author_profile: true
layout: single
lang: zh-CN
redirect_from: ["/cn/about/", "/cn/about.html"]
section: home
---

<div style="text-align: center; margin-bottom: 2em;">
  <h1 style="font-size: 2.5em; color: var(--global-text-color);">关于我</h1>
</div>

## 简介

我是杭州师范大学基础医学院生物学博士研究生（神经生物学方向），在浙江－比利时意识障碍联合实验室跟随狄海波教授和 Steven Laureys 教授开展研究。本科期间，我研究计算机视觉和行为识别。硕士期间，我研究如何从医学影像中区分个体差异与随时间发生的变化。现在，我结合脑电、功能磁共振和计算模型，研究意识障碍评估与脑机接口。

<div class="highlight-box">
  <div class="highlight-item">
    <i class="fas fa-graduation-cap" style="font-size: 1.2em; color: #4285F4;"></i>
    <p><strong>教育背景：</strong> 生物学博士在读（神经生物学方向），人工智能与自适应系统硕士（Distinction，均分79），计算机科学与技术（工学学士）</p>
  </div>
  <div class="highlight-item">
    <i class="fas fa-flask" style="font-size: 1.2em; color: #4285F4;"></i>
    <p><strong>研究方向：</strong> 意识障碍、计算神经科学、脑机接口、医学人工智能和计算机视觉</p>
  </div>
  <div class="highlight-item">
    <i class="fas fa-trophy" style="font-size: 1.2em; color: #4285F4;"></i>
    <p><strong>经历：</strong> Kaggle 竞赛专家（心电图数字化、科研图像篡改检测两项铜牌，播客收听时长预测前 4%，卡路里消耗预测前 5%）。曾获浙江省“挑战杯”大学生竞赛铜奖、全球脑机接口 × 医保创新场景大赛决赛三等奖，担任国家级大学生创新训练项目负责人。参与开发 4 项软件并完成软件著作权登记，撰写并提交 2 项发明专利申请。</p>
  </div>
</div>

---

<h2 id="科研学习与参与">代表性论文</h2>

<div class="publication-preview">
  <div class="publication-card">
    <i class="fas fa-file-alt" style="font-size: 1.2em; color: var(--global-text-color); margin-right: 0.5em;"></i>
    <div>
      {% assign article = site.publications | where: "order", 3 | first %}
      <h4>{{ article.title | escape }}</h4>
      <p><em>{{ article.venue }}</em> ({{ article.year }}) · DOI: <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    {% include academic/journal-metrics.html doi=article.doi %}
      <p>{{ article.contribution[1] }}</p>
      <p><a href="https://doi.org/{{ article.doi }}" target="_blank">访问论文</a></p>
    </div>
  </div>

  <div class="publication-card">
    <i class="fas fa-file-alt" style="font-size: 1.2em; color: var(--global-text-color); margin-right: 0.5em;"></i>
    <div>
      {% assign article = site.publications | where: "order", 2 | first %}
      <h4>{{ article.title | escape }}</h4>
      <p><em>{{ article.venue }}</em> ({{ article.year }}) · DOI: <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    {% include academic/journal-metrics.html doi=article.doi %}
      <p>{{ article.contribution[1] }}</p>
      <p><a href="https://doi.org/{{ article.doi }}" target="_blank">访问论文</a></p>
    </div>
  </div>

  <div class="publication-card">
    <i class="fas fa-file-alt" style="font-size: 1.2em; color: var(--global-text-color); margin-right: 0.5em;"></i>
    <div>
      {% assign article = site.publications | where: "order", 1 | first %}
      <h4>{{ article.title | escape }}</h4>
      <p><em>ACS Omega</em> (2025年6月) · DOI: <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    {% include academic/journal-metrics.html doi=article.doi %}
      <p>{{ article.contribution[1] }}</p>
      <p><a href="https://doi.org/{{ article.doi }}" target="_blank">访问论文</a></p>
    </div>
  </div>
</div>

<div class="download-button">
  <a href="/cn/publications/" class="btn btn-primary"><i class="fas fa-book-open"></i> 查看全部学术论文</a>
</div>

---

## 部分项目经历

<div class="projects-preview">
  {% assign featured = site.projects | where: 'project_key', 'bci-care' | where: 'lang', page.lang | first %}
  <div class="project-card">
    <div class="project-icon">
      <i class="fas fa-wave-square" style="font-size: 1.5em; color: #4285F4;"></i>
    </div>
    <div class="project-details">
      <h4><a href="{{ featured.url | relative_url }}">{{ featured.title | escape }}</a></h4>
      <p>{{ featured.excerpt | strip_html }}</p>
      <p class="tech-used">脑机接口 | 刺激呈现 | 事件记录 | 信号解码</p>
    </div>
  </div>

  {% assign featured = site.projects | where: 'project_key', 'medical-images' | where: 'lang', page.lang | first %}
  <div class="project-card">
    <div class="project-icon">
      <i class="fas fa-x-ray" style="font-size: 1.5em; color: #4285F4;"></i>
    </div>
    <div class="project-details">
      <h4><a href="{{ featured.url | relative_url }}">{{ featured.title | escape }}</a></h4>
      <p>{{ featured.excerpt | strip_html }}</p>
      <p class="tech-used">医学影像 | 变分自编码器 | 表征学习</p>
    </div>
  </div>

  {% assign featured = site.projects | where: 'project_key', 'ct-fusion' | where: 'lang', page.lang | first %}
  <div class="project-card">
    <div class="project-icon">
      <i class="fas fa-clinic-medical" style="font-size: 1.5em; color: #4285F4;"></i>
    </div>
    <div class="project-details">
      <h4><a href="{{ featured.url | relative_url }}">{{ featured.title | escape }}</a></h4>
      <p>{{ featured.excerpt | strip_html }}</p>
      <p class="tech-used">多期 CT | 特征融合 | 预后预测</p>
    </div>
  </div>
</div>

<div class="download-button">
  <a href="/cn/projects/" class="btn btn-primary"><i class="fas fa-project-diagram"></i> 查看全部项目</a>
</div>

---

## 部分竞赛与获奖

<div class="achievements-preview">
  <div class="achievement-card">
    <i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>
    <div>
      <h4>Recod.ai/LUC 科研图像篡改检测</h4>
      <p>铜牌 | 排名 {{ site.data.profile.competitions.recod.rank }} | Kaggle 全球竞赛</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>
    <div>
      <h4>PhysioNet - ECG图像数字化竞赛</h4>
      <p>铜牌 | 排名 {{ site.data.profile.competitions.ecg.rank }}（前7%） | Kaggle 全球竞赛</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <div>
      <h4>预测卡路里消耗竞赛</h4>
      <p>排名 {{ site.data.profile.competitions.calorie.rank }}（前5%） | Kaggle 全球竞赛</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <div>
      <h4>预测播客收听时间竞赛</h4>
      <p>排名 {{ site.data.profile.competitions.podcast.rank }}（前4%） | Kaggle 全球竞赛</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>
    <div>
      <h4>第十八届浙江省“挑战杯”大学生课外学术科技作品竞赛</h4>
      <p>浙江省铜奖</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-award" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <div>
      <h4>国家级大学生创新训练项目</h4>
      <p>项目负责人 · “烟视感”人工智能吸烟识别</p>
    </div>
  </div>
</div>

<div class="download-button">
  <a href="/cn/service/" class="btn btn-primary"><i class="fas fa-trophy"></i> 查看全部荣誉</a>
</div>

---

## 研究兴趣

<div class="research-interests">
  <div>
    <i class="fas fa-brain" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>意识与意识障碍</strong>：当患者无法用语言或动作回应时，脑电和功能磁共振能为意识评估提供哪些证据？
  </div>
  <div>
    <i class="fas fa-project-diagram" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>计算神经科学</strong>：神经回路如何保留过去的信息？这些信息又如何影响之后的选择？
  </div>
  <div>
    <i class="fas fa-wave-square" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>脑机接口</strong>：换一个人或换一天采集信号，解码器还能保持原来的表现吗？
  </div>
  <div>
    <i class="fas fa-eye" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>医学人工智能与计算机视觉</strong>：在已有临床数据的基础上，影像能为预测增加多少信息？换一组患者，结果是否一致？
  </div>
</div>

<style>
  /* Global styles */
  h2 {
    margin-top: 2em;
    margin-bottom: 1em;
    padding-bottom: 0.5em;
    border-bottom: 2px solid var(--global-border-color);
    color: var(--global-text-color);
    font-weight: 600;
  }

  hr {
    border: 0;
    height: 1px;
    background-image: linear-gradient(to right, rgba(0, 0, 0, 0), rgba(0, 0, 0, 0.15), rgba(0, 0, 0, 0));
    margin: 2em 0;
  }

  /* Highlight box */
  .highlight-box {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 1em;
    margin: 1.5em 0;
  }

  .highlight-item {
    flex: 1 0 30%;
    min-width: 250px;
    display: flex;
    align-items: flex-start;
    gap: 0.5em;
    padding: 1em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  }

  /* Research interests */
  .research-interests {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 1em;
  }

  .research-interests div {
    padding: 1em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
    color: var(--global-text-color);
  }

  .research-interests div:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  /* Current focus */
  .focus-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 1.5em;
    margin-top: 1em;
  }

  .focus-item {
    display: flex;
    align-items: flex-start;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    padding: 1em;
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
    color: var(--global-text-color);
  }

  .focus-item:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .focus-item h4 {
    margin: 0 0 0.5em 0;
    color: var(--global-text-color);
  }

  .focus-item p {
    margin: 0;
    font-size: 0.9em;
    color: var(--global-text-color-light);
  }

  /* Projects preview */
  .projects-preview {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.5em;
  }

  .project-card {
    display: flex;
    align-items: flex-start;
    gap: 1em;
    padding: 1em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
  }

  .project-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .project-icon {
    flex-shrink: 0;
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .project-details h4 {
    margin: 0 0 0.5em 0;
    color: var(--global-text-color);
  }

  .project-details p {
    margin: 0 0 0.5em 0;
    font-size: 0.9em;
    color: var(--global-text-color);
  }

  .tech-used {
    font-size: 0.8em !important;
    color: var(--global-text-color-light) !important;
    font-style: italic;
  }

  /* Achievements preview */
  .achievements-preview {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1em;
  }

  .achievement-card {
    display: flex;
    align-items: flex-start;
    gap: 1em;
    padding: 1em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
  }

  .achievement-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .achievement-card h4 {
    margin: 0 0 0.5em 0;
    color: var(--global-text-color);
  }

  .achievement-card p {
    margin: 0;
    font-size: 0.9em;
    color: var(--global-text-color);
  }

  /* Publications preview */
  .publication-preview {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.5em;
  }

  .publication-card {
    display: flex;
    align-items: flex-start;
    gap: 1em;
    padding: 1em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
  }

  .publication-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .publication-card h4 {
    margin: 0 0 0.5em 0;
    color: var(--global-text-color);
  }

  .publication-card p {
    margin: 0 0 0.3em 0;
    font-size: 0.9em;
    color: var(--global-text-color-light);
  }

  /* Questions and goals */
  .question-item,
  .goal-item {
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    padding: 1em;
    margin-bottom: 1em;
    transition: all 0.2s ease-in-out;
    color: var(--global-text-color);
  }

  .question-item:hover,
  .goal-item:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .question-item h4,
  .goal-item h4 {
    margin: 0;
    color: var(--global-text-color);
    display: flex;
    align-items: center;
  }

  /* Icon consistency */
  .fa, .fas, .far, .fab {
    color: inherit;
  }

  /* Responsive adjustments */
  @media (max-width: 768px) {
    .highlight-box,
    .focus-grid,
    .research-interests {
      grid-template-columns: 1fr;
    }

    .highlight-item {
      flex: 1 0 100%;
    }
  }
</style>
