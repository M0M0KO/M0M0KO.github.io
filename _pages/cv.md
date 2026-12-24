---
layout: archive
section: cv
title: "Curriculum Vitae"
permalink: /cv/
author_profile: true
lang: en
redirect_from: ["/resume", "/resume/", "/cv-json/", "/resume-json", "/resume-json/"]
---

{% if jekyll.environment == 'print' %}
{% include academic/context.html %}
{% include academic/cv.html %}
{% else %}
{% include base_path %}

<div style="text-align: center; margin-bottom: 1.5em;">
  <p style="font-size: 1.1em; color: var(--global-text-color); font-style: italic; max-width: 800px; margin: 0 auto;">
PhD student in Biology (Neurobiology) | Hangzhou Normal University
  </p>

  <div class="download-button">
    <a href="{{ base_path }}/files/CV.pdf" class="btn btn-primary"><i class="fas fa-download"></i> Download CV (PDF)</a>
  </div>
</div>

---

## Education

<div class="education">
  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>PhD student in Biology</h3>
    <p><em>{{ site.data.profile.education[0].place[0] }}</em><br>
    Hangzhou, China | Sep 2026 – present</p>
    <ul>
      <li><strong>Research focus:</strong> Neurobiology, with a focus on disorders of consciousness, computational neuroscience and brain–computer interfaces.</li>
      <li><strong>Laboratory:</strong> Zhejiang–Belgium Joint Laboratory for Disorders of Consciousness</li>
      <li><strong>Supervisors:</strong> Prof. Haibo Di and Prof. Steven Laureys</li>
    </ul>
  </div>

  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>MSc in Artificial Intelligence and Adaptive Systems (Distinction)</h3>
    <p><em>{{ site.data.profile.education[1].place[0] }}</em><br>
    Hangzhou, China | Sep 2024 – Jan 2026</p>
    <ul>
      <li><strong>Research focus:</strong> I incorporated a physical model into a variational autoencoder (VAE) to study how its latent variables represent anatomy, identity and changes over time.</li>
      <li><strong>Supervisors:</strong> Assistant Professors Temitayo Olugbade and Peter Wijeratne (University of Sussex), and Prof. Mande Xie (Zhejiang Gongshang University)</li>
      <li><strong>Thesis:</strong> <em>Disentangling physics, anatomical, time, and identity information in latent variables of medical images</em> (interpretable representation learning in Alzheimer’s disease imaging)</li>
      <li><strong>Overall mark:</strong> 79</li>
      <li><strong>Core courses:</strong> Intelligence in Animals and Machines, Intelligent Systems Techniques, Image Processing, Natural Language Processing, Machine Learning</li>
      <li><strong>Campus activities:</strong> Class committee member</li>
    </ul>
  </div>

  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Bachelor of Engineering in Computer Science and Technology</h3>
    <p><em>{{ site.data.profile.education[2].place[0] }}</em><br>
    Wenzhou, China | Sep 2019 – Jun 2023</p>
    <ul>
      <li><strong>Thesis advisor:</strong> Prof. Fangjun Kuang</li>
      <li><strong>Thesis:</strong> <em>Smoking behavior detection based on deep learning and skeletal framework</em></li>
      <li><strong>GPA:</strong> 3.41/5.0 (84.7/100)</li>
      <li><strong>Relevant coursework:</strong> Data Structures and Algorithms, Python Programming, Data Analysis, Machine Learning</li>
      <li><strong>Campus activities:</strong> Student union staff member and university club president</li>
    </ul>
  </div>
</div>

---

## Projects & Internship Experience

<div class="experience">
  <div class="experience-entry">
    <h3><i class="fas fa-flask" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Jiannaoqiao team · Global Brain–Computer Interface × Healthcare Security Innovation Competition</h3>
    <p>Functional Rehabilitation and Intelligent Care · Third Prize in the Finals | 2026</p>
    <ul><li>First-listed student member and team contact</li><li>I helped design the operator interface and stimulus presentation sequence. I implemented event logging and stimulus timestamps, worked on displaying decoded responses after each task and prepared technical documentation.</li></ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-building" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Intern</h3>
    <p><em>Zhejiang University Urban — Rural Planning & Design Institute Co., Ltd</em><br>
    Hangzhou, China | Sep 2025 - Apr 2026</p>
    <ul>
      <li>I worked on document previews, format conversion and OCR. Reviewers can trace extracted clauses back to the original page and paragraph, pause a review and resume it later.</li>
      <li>I used LangChain to coordinate agents that extract information, call tools, perform calculations and compile results. I also worked on tracking task dependencies and execution status.</li>
    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-project-diagram" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Government–Industry Collaboration · Porting Object Detection Models Across Hardware Platforms</h3>
    <p><em>Industry partner</em><br>
    2025</p>
    <ul>
      <li>Migrated CUDA‑based YOLOv8 training/inference pipeline to Ascend processors</li>
      <li>Adapted operators and tested communication during distributed training</li>
      <li>Compared mAP across platforms and optimized data loading and graph execution; supported containerized deployment</li>
    </ul>
  </div>
  <div class="experience-entry">
    <h3><i class="fas fa-users" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Student Team Leader, National Innovation Training Project</h3>
    <p><em>Wenzhou Business College</em><br>
    June 2022 - June 2023</p>
    <ul>
      <li>Led a team of five on the “烟视感” smoking detection project and tested attention modules in YOLO</li>
      <li>Implemented and tested self-attention module modifications, exploring methods to improve detection accuracy</li>
      <li>Co-registered three software copyrights and contributed to one patent application</li>
      <li><strong>Technologies:</strong> PyTorch, YOLO, Computer Vision, OpenCV</li>
      <li><strong>Advisor:</strong> Prof. Siyang Zhang</li>
    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-flask" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Research Internship and Collaboration</h3>
    <p><em>Wenzhou Medical University First Affiliated Hospital - Hepato-Pancreato-biliary Surgery Laboratory</em><br>
    Wenzhou, China | Internship: Sep 2022 – Jan 2023</p>
    <ul>
      <li>My collaboration with the lab began before the internship and continued afterward through joint publications. I worked on medical image preprocessing software and machine learning analyses for clinical research. The hospital registered the software in February 2022 (2022SR0252378).</li>
      <li>Contributed to deep learning models for leukemia diagnosis based on tongue image analysis</li>
      <li>Helped create machine learning algorithms for exosome feature analysis in hepatocellular carcinoma research, contributing to a paper published in Frontiers in Cell and Developmental Biology</li>
      <li><strong>Technologies:</strong> PyTorch, TensorFlow, OpenCV</li>
    </ul>
  </div>
</div>

---

## Publications

<div class="publications">
  {% assign article = site.publications | where: "order", 3 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>Journal:</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>Authors:</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[0] }}</p>
  </div>


  {% assign article = site.publications | where: "order", 2 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>Journal:</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>Authors:</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[0] }}</p>
  </div>

  {% assign article = site.publications | where: "order", 1 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>Journal:</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>Authors:</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[0] }}</p>
  </div>

  </div>

## Preprints

<div class="publications">
  {% assign preprints = site.publications | where: "kind", "preprint" %}
  {% for article in preprints %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" aria-hidden="true"></i> <a href="{{ article.paperurl }}">{{ article.title | escape }}</a></h3>
    <p>{{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }} · <em>{{ article.venue }}</em> ({{ article.year }}) · DOI: <a href="https://doi.org/{{ article.doi }}">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[0] }}</p>
  </div>
  {% endfor %}
</div>

## Technical support (non-author role)
{: #technical-support}

<div class="publications">
  {% assign article = site.publications | where: "order", 4 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>Journal:</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>Authors:</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[0] }}</p>
  </div>

</div>

---

## Software Copyrights & Patent Applications
{: #software-copyrights--patent-application}

[Public software and registrations](/software/)

<div class="patents">
  <div class="patent-item">
    <h3><i class="fas fa-file-contract" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Patent Applications</h3>
    {% include academic/patent-record.html %}
  </div>

  <div class="software-copyrights">
    <h3><i class="fas fa-file-code" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Software Copyrights</h3>
    <p>I helped develop four software programs and prepared and submitted all four software copyright applications. All four were registered. The First Affiliated Hospital of Wenzhou Medical University holds the copyright to the medical imaging software. I share the copyrights to the other three with Wenzhou Business College and fellow developers.</p>
    <ul>
      {% for row in site.data.profile.copyrights %}
      <li>
        <strong>{{ row[1] }}</strong> ({{ row[0] }})<br>
        <em>Registered: {{ row[3] }}</em><br>
      </li>
      {% endfor %}
    </ul>
  </div>
</div>

---

## Academic Achievements & Awards

<div class="achievements">
  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-user-check" aria-hidden="true" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i><a href="/service/#service">{{ site.data.profile.service[0].note[0] }} (SMC)</a></h4>
      <p><strong>Peer reviewer</strong> | {{ site.data.profile.service[0].dates[0] }}</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-trophy" aria-hidden="true" style="color: #4285F4;"></i> {{ site.data.profile.awards[0].title[0] }}</h4>
      <p>{{ site.data.profile.awards[0].note[0] }} | 2026</p>
    </div>
  </div>

  {% include academic/cv-competitions.html lang_index=0 %}

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>18th Challenge Cup College Student Competition</h4>
      <p><strong>Bronze Medal</strong> | Zhejiang Province Level | May 2023</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-award" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>4th National "Chuanzhi Cup" IT Skills Competition</h4>
      <p><strong>Provincial Excellent Award</strong> | Zhejiang Province | December 2021</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-award" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>2023 Wenzhou Computer Society Student Member Innovation and Entrepreneurship Award</h4>
      <p><strong>Third Prize</strong> | Wenzhou | April 2024</p>
    </div>
  </div>
</div>

---

## Projects

<div class="projects">
  {% assign project = site.data.profile.projects | where: "id", "documents" | first %}
  <div class="project-entry">
    <h3><i class="fas fa-{{ site.data.project_icons["documents"] }}" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Document review and multi-agent workflows</h3>
    <div class="project-details">
      <p>I worked on document previews, format conversion and OCR. Reviewers can trace extracted clauses back to the original page and paragraph, pause a review and resume it later.</p>
      <p>I used LangChain to coordinate agents that extract information, call tools, perform calculations and compile results. I also worked on tracking task dependencies and execution status.</p>
      <p><strong>Date:</strong> {{ project.dates[0] }}</p>
    </div>
  </div>
  <div class="project-entry">
    <h3><i class="fas fa-microscope" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Multimodal 3D Medical Image Segmentation</h3>
    <div class="project-details">
      <p>I worked on 3D segmentation of T2-weighted and diffusion-weighted MRI scans.</p>
      <ul>
        <li>Prepared NIfTI images and checked image alignment and segmentation masks</li>
        <li>Compared 3D U-Net, Swin UNETR, TransUNet and DeepLabV3+</li>
        <li>Normalized image intensities and combined segmentation masks</li>
        <li>Converted 3D volumes to 2D slices for models with different input requirements</li>
      </ul>
      <p><strong>Technologies:</strong> Python, Deep Learning, 3D Segmentation, Multimodal Fusion, NiBabel, MONAI</p>
      <p><strong>Date:</strong> April 2025</p>


    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-disease" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Disease Detection Using Deep Learning</h3>
    <div class="project-details">
      <p>I compared YOLOv8 variants for locating diabetic foot ulcers in photographs.</p>
      <ul>
        <li>Tested GAM, CBAM, ECA, CoordAtt and Triplet Attention for ulcer localization</li>
        <li>Compared CARAFE and DySample for upsampling feature maps</li>
        <li>Tested triplet loss, Inner-CIoU and Focus Loss on ulcers of different sizes</li>
        <li>Evaluated dynamic convolution for detecting ulcers in diabetic foot images</li>
        <li>Prepared images and annotations for training and validation</li>
        <li>Compared detection accuracy and inference speed across YOLOv8 variants</li>
        <li>Visualized feature importance and attention maps to inspect model predictions</li>
      </ul>
      <p><strong>Technologies:</strong> PyTorch, YOLO, Attention Mechanisms (GAM/CBAM/ECA), Custom Loss Functions, Feature Upsampling Techniques, Dynamic Convolutions</p>
      <p><strong>Date:</strong> August 2024</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-shield-alt" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Twitter Quality and Spam Detection System</h3>
    <div class="project-details">
      <p>I compared naïve Bayes and a two-layer LSTM for classifying spam in 11,968 tweets.</p>
      <ul>
        <li>Normalized text and handled missing values</li>
        <li>Combined TF–IDF features with activity measures and follower-to-following ratios</li>
        <li>Examined sentiment and text patterns in tweets labeled as spam</li>
        <li>Used grid search to tune naïve Bayes and cross-validation to compare classifiers</li>
        <li>Used ROC curves and confusion matrices to examine classification errors at different thresholds</li>
      </ul>
      <p><strong>Technologies:</strong> Python, NLTK, scikit-learn, TensorFlow/Keras, Pandas, Matplotlib, Seaborn</p>
      <p><strong>Date:</strong> August 2024</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-home" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Airbnb Price Analysis and Prediction System</h3>
    <div class="project-details">
      <p>I modeled New York City Airbnb prices using location and property characteristics.</p>
      <ul>
        <li>Mapped approximately 49,000 listings and compared prices across neighborhoods</li>
        <li>Overlaid listing coordinates on neighborhood boundaries with GeoPandas and Contextily</li>
        <li>Encoded categorical variables such as room type</li>
        <li>Compared a random forest and a two-hidden-layer neural network using MAE and RMSE</li>
        <li>Created a classification model to categorize listings into price brackets</li>
        <li>Built interactive maps of listing prices and property types</li>
      </ul>
      <p><strong>Technologies:</strong> Python, Pandas, Scikit-learn, GeoPandas, Matplotlib, Seaborn, RandomForest</p>
      <p><strong>Date:</strong> January 2024</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-comment" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Airline Sentiment Analysis System</h3>
    <div class="project-details">
      <p>I classified airline tweets as positive, negative or neutral. <a href="https://github.com/M0M0KO/airline-sentiment" target="_blank"><i class="fab fa-github"></i> GitHub</a></p>
      <ul>
        <li>Preprocessed hashtags, mentions, emojis and URLs in airline tweets</li>
        <li>Compared text features including TF-IDF and n-grams</li>
        <li>Compared naïve Bayes and a two-layer LSTM</li>
        <li>Reviewed misclassified tweets to identify which sentiment labels the models confused</li>
        <li>Plotted sentiment distributions using Matplotlib, Seaborn and Plotly</li>
      </ul>
      <p><strong>Technologies:</strong> Python, NLTK, spaCy, scikit-learn, Pandas, Matplotlib, Seaborn, Plotly, WordCloud</p>
      <p><strong>Date:</strong> December 2023</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-smoking" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Smoking Behavior Detection System</h3>
    <div class="project-details">
      <p>For my undergraduate thesis, I combined YOLO and MediaPipe to recognize smoking gestures in video.</p>
      <ul>
        <li>Located cigarettes in video frames with YOLO</li>
        <li>Implemented MediaPipe for real-time skeletal tracking and pose estimation</li>
        <li>Tracked hand-to-mouth movements over time</li>
      </ul>
      <p><strong>Technologies:</strong> YOLO, MediaPipe, Pose Estimation, Action Recognition, PyTorch, OpenCV</p>
      <p><strong>Date:</strong> April 2023</p>
      <p><strong>Outcomes:</strong> Patent application (202310277784.1), 3 software copyrights, thesis received outstanding evaluation</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-heartbeat" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Classification of Self-Reported Heart Disease in the BRFSS Survey</h3>
    <div class="project-details">
      <p>I studied how health indicators relate to self-reported heart disease. <a href="https://github.com/M0M0KO/heart-disease-prediction" target="_blank"><i class="fab fa-github"></i> GitHub</a></p>
      <ul>
        <li>Analyzed health metrics from the CDC's BRFSS survey dataset</li>
        <li>Preprocessed survey responses and selected features</li>
        <li>Compared k-nearest neighbors, support vector machines, random forests and naïve Bayes using cross-validation</li>
        <li>Visualized relationships between health factors</li>
      </ul>
      <p><strong>Technologies:</strong> Python, TensorFlow 2.11.0, scikit-learn, Pandas, NumPy, Matplotlib, Seaborn</p>
      <p><strong>Date:</strong> May 2022</p>
    </div>
  </div>

</div>

---

## Research Interests

I study disorders of consciousness, computational neuroscience and brain–computer interfaces. [Research questions](/research/) · [Projects](/projects/)

<div class="research-interests">
  <div class="interest-area">
    <h3><i class="fas fa-brain" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Medical Artificial Intelligence</h3>
    <ul>
      <li>Comparing deep learning models for medical image classification and segmentation</li>
      <li>Multi-modal integration and feature extraction for clinical data</li>
      <li>Exploring computer-aided diagnosis systems for real-world clinical use</li>
    </ul>
  </div>

  <div class="interest-area">
    <h3><i class="fas fa-robot" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Embodied Intelligence</h3>
    <ul>
      <li>Studying how robots may acquire intelligence through physical interaction with the world</li>
      <li>Exploring the connection between perception and action in embodied agents</li>
      <li>Learning reinforcement learning for robotics applications</li>
    </ul>
  </div>

  <div class="interest-area">
    <h3><i class="fas fa-eye" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Computer Vision</h3>
    <ul>
      <li>Attention-based object detection architectures</li>
      <li>Human pose estimation and behavior recognition</li>
      <li>Visual feature extraction for real-world applications</li>
    </ul>
  </div>

  <div class="interest-area">
    <h3><i class="fas fa-users" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Multi-Agent Systems</h3>
    <ul>
      <li>Understanding how multiple agents collaborate</li>
      <li>How individual actions shape collective decisions</li>
      <li>Information sharing and task allocation among agents</li>
    </ul>
  </div>
</div>

---

## Technical Skills

<div class="skills-section">
  <div class="skills-grid">
    <div class="skill-category">
      <h3><i class="fas fa-code" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Programming Languages</h3>
      <ul>
        <li>Python</li>
        <li>C, Java, SQL</li>
        <li>C#, JavaScript, Vue</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-brain" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>AI & Machine Learning</h3>
      <ul>
        <li><strong>Frameworks:</strong> PyTorch, TensorFlow</li>
        <li><strong>Areas:</strong> Computer Vision, Deep Learning, Reinforcement Learning</li>
        <li><strong>Techniques:</strong> CNNs, Attention Mechanisms, Transfer Learning</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-tools" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Development Tools</h3>
      <ul>
        <li><strong>Version Control:</strong> Git, GitHub</li>
        <li><strong>Documentation:</strong> LaTeX, Markdown</li>
        <li><strong>Environment:</strong> Linux, Jupyter, Docker</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-chart-bar" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Data Analysis</h3>
      <ul>
        <li><strong>Libraries:</strong> NumPy, Pandas, SciPy</li>
        <li><strong>Visualization:</strong> Matplotlib, Seaborn, Plotly</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-language" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Languages</h3>
      <ul>
        <li><strong>Chinese:</strong> Native speaker</li>
        <li><strong>English:</strong> IELTS 6.0 (L 6.5 / R 6.5 / W 5.5 / S 6.0); CET‑6 467</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-certificate" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Certifications</h3>
      <ul>
        <li>Huawei Cloud DevCloud Summer Training Competition, Beijing (2021)</li>
        <li>Python Programming and Data Visualization in Practice (Shandong University, 2022)</li>
        <li>Artificial Intelligence General Course: From Scratch to EasyDL in Practice (Shandong University, 2022)</li>
        <li>Deep Learning from Scratch (Shandong University, 2022)</li>
      </ul>
    </div>
  </div>
</div>

---

## References

<div class="references">
  <p>Professional and academic references can be provided upon request.</p>
</div>

<style>
  /* Global Styles */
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

  .download-button {
    text-align: center;
    margin: 1.5em 0;
  }

  .btn-primary {
    display: inline-block;
    padding: 0.5em 1em;
    background-color: #2a76dd;
    color: white;
    text-decoration: none;
    border-radius: 4px;
    font-weight: bold;
    transition: background-color 0.3s ease;
  }

  .btn-primary:hover {
    background-color: #1a66cd;
    text-decoration: none;
  }

  /* Section Styles */
  .education-entry,
  .experience-entry,
  .project-entry,
  .paper {
    margin-bottom: 2em;
    padding: 1.5em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
  }

  .education-entry:hover,
  .experience-entry:hover,
  .project-entry:hover,
  .paper:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .education-entry h3,
  .experience-entry h3,
  .project-entry h3,
  .paper h3,
  .interest-area h3 {
    margin-bottom: 0.8em;
    color: var(--global-text-color);
    font-weight: 600;
    border-bottom: 1px solid var(--global-border-color);
    padding-bottom: 0.5em;
  }

  .education-entry p,
  .experience-entry p,
  .project-entry p,
  .paper p {
    margin: 0.5em 0;
    line-height: 1.5;
    color: var(--global-text-color);
  }

  .education-entry ul,
  .experience-entry ul,
  .project-details ul,
  .interest-area ul,
  .current-learning ul,
  .key-resources ul,
  .software-copyrights ul {
    padding-left: 1.5em;
    color: var(--global-text-color);
  }

  .education-entry li,
  .experience-entry li,
  .project-details li,
  .interest-area li,
  .current-learning li,
  .key-resources li,
  .software-copyrights li {
    margin-bottom: 0.5em;
    line-height: 1.4;
  }

  .project-details {
    margin-top: 1em;
  }

  /* Publication Styles */
  .contribution {
    font-style: italic;
    color: var(--global-text-color-light);
    border-left: 3px solid var(--global-border-color);
    padding-left: 10px;
    margin-top: 0.8em;
    background-color: var(--global-bg-color);
    padding: 0.5em 1em;
    border-radius: 0 4px 4px 0;
  }

  /* Research Interests */
  .research-interests {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
    grid-gap: 1.5em;
  }

  .interest-area {
    padding: 1.5em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
  }

  .interest-area:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  /* Skills Grid */
  .skills-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    grid-gap: 1.5em;
  }

  .skill-category {
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    padding: 1.5em;
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
  }

  .skill-category:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .skill-category h3 {
    margin-top: 0;
    margin-bottom: 0.8em;
    color: var(--global-text-color);
    font-weight: 600;
    border-bottom: 1px solid var(--global-border-color);
    padding-bottom: 0.5em;
  }

  /* Achievements */
  .achievements {
    display: grid;
    grid-template-columns: 1fr;
    grid-gap: 1.5em;
  }

  .achievement-item {
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    padding: 1.5em;
    transition: all 0.2s ease-in-out;
  }

  .achievement-item:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .achievement-content h4 {
    margin: 0 0 0.5em 0;
    color: var(--global-text-color);
    display: flex;
    align-items: center;
    font-weight: 600;
  }

  .achievement-content p {
    margin: 0.5em 0;
    font-size: 0.95em;
    line-height: 1.5;
    color: var(--global-text-color);
  }

  .achievement-desc {
    font-size: 0.9em !important;
    color: var(--global-text-color-light) !important;
    margin-top: 0.5em !important;
  }

  /* Patents and Software */
  .patents {
    margin-bottom: 2em;
  }

  .patent-item {
    padding: 1.5em;
    border-radius: 8px;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    transition: all 0.2s ease-in-out;
    margin-bottom: 1.5em;
  }

  .patent-item:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .patent-item h3 {
    margin-top: 0;
    margin-bottom: 0.8em;
    color: var(--global-text-color);
    font-weight: 600;
    border-bottom: 1px solid var(--global-border-color);
    padding-bottom: 0.5em;
  }

  .patent-item p {
    margin: 0.3em 0;
    line-height: 1.4;
    color: var(--global-text-color);
  }

  .software-copyrights {
    padding: 1.5em;
    border-radius: 8px;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  }

  .software-copyrights h3 {
    margin-top: 0;
    margin-bottom: 0.8em;
    color: var(--global-text-color);
    font-weight: 600;
    border-bottom: 1px solid var(--global-border-color);
    padding-bottom: 0.5em;
  }

  .software-copyrights li {
    margin-bottom: 1em;
    color: var(--global-text-color);
  }

  /* Professional Development */
  .professional-development > div {
    padding: 1.5em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    margin-bottom: 1.5em;
    transition: all 0.2s ease-in-out;
  }

  .professional-development > div:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  }

  .professional-development h3 {
    margin-top: 0;
    margin-bottom: 0.8em;
    color: var(--global-text-color);
    font-weight: 600;
    border-bottom: 1px solid var(--global-border-color);
    padding-bottom: 0.5em;
  }

  /* References */
  .references {
    padding: 1.5em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-border-color);
    border-radius: 8px;
    text-align: center;
    font-style: italic;
    color: var(--global-text-color);
  }

  /* Icons */
  .fa, .fas, .far, .fab {
    color: var(--global-text-color);
  }

  .achievement-content .fas {
    color: inherit;
  }

  /* Responsive Adjustments */
  @media (max-width: 768px) {
    .research-interests,
    .skills-grid {
      grid-template-columns: 1fr;
    }
  }
</style>
{% endif %}
