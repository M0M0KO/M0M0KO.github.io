---
permalink: /
title: ""
description: "Jiatao Yan is a PhD student in Biology at Hangzhou Normal University specializing in neurobiology. He studies disorders of consciousness, computational neuroscience and brain–computer interfaces."
author_profile: true
lang: en
redirect_from: ["/about/", "/about.html", "/tags/", "/categories/", "/add-publication-guide/", "/markdown/", "/nmp.html", "/non-menu-page/", "/nmp/", "/md/", "/talkmap.html", "/talkmap/map.html", "/markdown.html", "/collection-archive/", "/page-archive/", "/archive-layout-with-content/", "/posts/2013/08/blog-post-2/", "/posts/2012/08/blog-post-1/", "/posts/2012/08/blog-post-4/", "/posts/2014/08/blog-post-3/"]
section: home
---

<div style="text-align: center; margin-bottom: 2em;">
  <h1 style="font-size: 2.5em; color: var(--global-text-color);">About Me</h1>
</div>

## At a Glance

I’m a PhD student in Biology specializing in neurobiology at the School of Basic Medical Sciences, Hangzhou Normal University. I work with Prof. Haibo Di and Prof. Steven Laureys at the Zhejiang–Belgium Joint Laboratory for Disorders of Consciousness. As an undergraduate, I worked on computer vision and activity recognition. During my MSc, I studied how to distinguish changes over time from differences between individuals in medical images. I now use EEG, fMRI and computational models to study disorders of consciousness and brain–computer interfaces.

<div class="highlight-box">
  <div class="highlight-item">
    <i class="fas fa-graduation-cap" style="font-size: 1.2em; color: #4285F4;"></i>
    <p><strong>Education:</strong> PhD student in Biology (Neurobiology), MSc in Artificial Intelligence and Adaptive Systems (Distinction, Overall 79), Bachelor of Engineering in Computer Science and Technology</p>
  </div>
  <div class="highlight-item">
    <i class="fas fa-flask" style="font-size: 1.2em; color: #4285F4;"></i>
    <p><strong>Research Areas:</strong> Disorders of consciousness, computational neuroscience, BCI, medical AI and computer vision</p>
  </div>
  <div class="highlight-item">
    <i class="fas fa-trophy" style="font-size: 1.2em; color: #4285F4;"></i>
    <p><strong>Experience:</strong> Kaggle Competitions Expert (bronze medals in ECG digitization and scientific image forgery detection, top 4% in podcast listening time prediction and top 5% in calorie expenditure prediction). I won a provincial bronze medal in the Challenge Cup and shared third prize in the finals of the Global Brain–Computer Interface × Healthcare Security Innovation Competition. I led a national undergraduate innovation project and prepared applications for four software copyright registrations and two invention patents.</p>
  </div>
</div>

---

## Selected Publications
{: #research-learning-and-participation}

<div class="publication-preview">
  <div class="publication-card">
    <i class="fas fa-file-alt" style="font-size: 1.2em; color: var(--global-text-color); margin-right: 0.5em;"></i>
    <div>
      {% assign article = site.publications | where: "order", 3 | first %}
      <h4>{{ article.title | escape }}</h4>
      <p><em>{{ article.venue }}</em> ({{ article.year }}) · DOI: <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    {% include academic/journal-metrics.html doi=article.doi %}
      <p>{{ article.contribution[0] }}</p>
      <p><a href="https://doi.org/{{ article.doi }}" target="_blank">Access paper</a></p>
    </div>
  </div>

  <div class="publication-card">
    <i class="fas fa-file-alt" style="font-size: 1.2em; color: var(--global-text-color); margin-right: 0.5em;"></i>
    <div>
      {% assign article = site.publications | where: "order", 2 | first %}
      <h4>{{ article.title | escape }}</h4>
      <p><em>{{ article.venue }}</em> ({{ article.year }}) · DOI: <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    {% include academic/journal-metrics.html doi=article.doi %}
      <p>{{ article.contribution[0] }}</p>
      <p><a href="https://doi.org/{{ article.doi }}" target="_blank">Access paper</a></p>
    </div>
  </div>

  <div class="publication-card">
    <i class="fas fa-file-alt" style="font-size: 1.2em; color: var(--global-text-color); margin-right: 0.5em;"></i>
    <div>
      {% assign article = site.publications | where: "order", 1 | first %}
      <h4>{{ article.title | escape }}</h4>
      <p><em>ACS Omega</em> (June 2025) · DOI: <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    {% include academic/journal-metrics.html doi=article.doi %}
      <p>{{ article.contribution[0] }}</p>
      <p><a href="https://doi.org/{{ article.doi }}" target="_blank">Access paper</a></p>
    </div>
  </div>
</div>

<div class="download-button">
  <a href="/publications/" class="btn btn-primary"><i class="fas fa-book-open"></i> View all publications</a>
</div>

---

## Selected Projects

 <div class="projects-preview">
  {% assign featured = site.projects | where: 'project_key', 'bci-care' | where: 'lang', page.lang | first %}
  <div class="project-card">
    <div class="project-icon">
      <i class="fas fa-wave-square" style="font-size: 1.5em; color: #4285F4;"></i>
    </div>
    <div class="project-details">
      <h4><a href="{{ featured.url | relative_url }}">{{ featured.title | escape }}</a></h4>
      <p>{{ featured.excerpt | strip_html }}</p>
      <p class="tech-used">Brain–computer interfaces | Stimulus timing | Event logging | Signal decoding</p>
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
      <p class="tech-used">Medical imaging | Variational autoencoders | Representation learning</p>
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
      <p class="tech-used">Multiphase CT | Feature fusion | Prognosis</p>
    </div>
  </div>
</div>

<div class="download-button">
  <a href="/projects/" class="btn btn-primary"><i class="fas fa-project-diagram"></i> View all projects</a>
</div>

---

## Selected Competitions and Awards

<div class="achievements-preview">
  <div class="achievement-card">
    <i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>
    <div>
      <h4>Recod.ai/LUC · Scientific image forgery detection</h4>
      <p>Bronze Medal | Ranked {{ site.data.profile.competitions.recod.rank }} | Kaggle Global Competition</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>
    <div>
      <h4>PhysioNet - Digitization of ECG Images</h4>
      <p>Bronze Medal | Ranked {{ site.data.profile.competitions.ecg.rank }} (Top 7%) | Kaggle Global Competition</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <div>
      <h4>Predict Calorie Expenditure Competition</h4>
      <p>Ranked {{ site.data.profile.competitions.calorie.rank }} (Top 5%) | Kaggle Global Competition</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <div>
      <h4>Predict Podcast Listening Time Competition</h4>
      <p>Ranked {{ site.data.profile.competitions.podcast.rank }} (Top 4%) | Kaggle Global Competition</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>
    <div>
      <h4>18th Zhejiang Challenge Cup</h4>
      <p>Provincial bronze award</p>
    </div>
  </div>

  <div class="achievement-card">
    <i class="fas fa-award" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <div>
      <h4>National-level Undergraduate Innovation Training Program</h4>
      <p>Team lead · “烟视感” smoking detection project</p>
    </div>
  </div>
</div>

<div class="download-button">
  <a href="/service/" class="btn btn-primary"><i class="fas fa-trophy"></i> View all awards</a>
</div>

---

## Research Interests

<div class="research-interests">
  <div>
    <i class="fas fa-brain" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>Consciousness and its disorders</strong>: What can EEG and fMRI tell us about awareness when a patient cannot respond through speech or movement?
  </div>
  <div>
    <i class="fas fa-project-diagram" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>Computational neuroscience</strong>: How do neural circuits retain information from earlier events and use it to guide decisions?
  </div>
  <div>
    <i class="fas fa-wave-square" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>Brain–computer interfaces</strong>: How well do neural decoders work across people and recording sessions?
  </div>
  <div>
    <i class="fas fa-eye" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>
    <strong>Medical AI and computer vision</strong>: When do images improve predictions based on clinical data, and do those gains hold in other populations?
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

{% comment %}
Template information removed. This site uses the Academic Pages template.
{% endcomment %}
