---
layout: archive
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
PhD student in Neurobiology | Hangzhou Normal University
  </p>

  <div class="download-button">
    <a href="{{ base_path }}/files/CV.pdf" class="btn btn-primary"><i class="fas fa-download"></i> Download CV (PDF)</a>
  </div>
</div>

---

## Education

<div class="education">
  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>PhD student in Neurobiology</h3>
    <p><em>School of Basic Medical Sciences, Hangzhou Normal University</em><br>
Sep 2026 – present</p>
    <ul><li>Zhejiang–Belgium Joint Laboratory for Disorders of Consciousness. Supervisors: Prof. Haibo Di and Prof. Steven Laureys.</li></ul>
  </div>
  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>M.S. in Artificial Intelligence and Adaptive Systems (Distinction)</h3>
    <p><em>Sussex Artificial Intelligence Institute, Zhejiang Gongshang University</em><br>
    Hangzhou, China | Sep 2024 - Jan 2026</p>
    <ul>
      <li><strong>Core Courses:</strong> Intelligence in Animals and Machines, Intelligent Systems Techniques, Image Processing, Natural Language Processing, Machine Learning</li>
      <li><strong>Supervisors:</strong> Assistant Professor Temitayo Olugbade (University of Sussex), Assistant Professor Peter Wijeratne (University of Sussex), and Professor Xie Mande (Zhejiang Gongshang University)</li>
      <li><strong>Research Direction:</strong> Integrating physics models into a VAE framework to enhance latent-space interpretability.</li>
      <li><strong>Overall Average:</strong> 79</li>
      <li><strong>Thesis Title:</strong> Disentangling physics, anatomical, time, and identity information in latent variables of medical images (interpretable representation learning for Alzheimer's disease-related medical imaging)</li>
    </ul>
  </div>

  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>B.S. in Computer Science and Technology</h3>
    <p><em>Wenzhou Business College</em><br>
    Wenzhou, China | 2019-2023</p>
    <ul>
      <li><strong>GPA:</strong> 3.41/5.0 (84.7/100)</li>
      <li><strong>Thesis:</strong> "Smoking behavior detection based on deep learning and skeletal framework"</li>
      <li><strong>Relevant Coursework:</strong> Data Structures and Algorithms, Python Programming, Data Analysis, Machine Learning</li>
      <li><strong>Thesis Advisor:</strong> Prof. Fangjun Kuang</li>
      <li><strong>Leadership:</strong> Student union staff and club president during undergraduate study; class committee member during graduate study</li>
    </ul>
  </div>
</div>

---

## Projects & Internship Experience

<div class="experience">
  <div class="experience-entry">
    <h3><i class="fas fa-flask" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Jiannaoqiao team · Brain–computer interface competition</h3>
    <p>Functional rehabilitation and intelligent care | 2026</p>
    <ul><li>I helped design the workflow and develop the code and documentation for a non-invasive BCI prototype.</li><li>I worked on the operator interface, event timing and logging, and the display of decoded responses after each task.</li></ul>
  </div>
  <div class="experience-entry">
    <h3><i class="fas fa-flask" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Research Intern</h3>
    <p><em>Wenzhou Medical University First Affiliated Hospital - Hepato-Pancreato-biliary Surgery Laboratory</em><br>
    Wenzhou, China | Sept 2022 - Jan 2023</p>
    <ul>
      <li>Assisted in developing medical image preprocessing software for clinical applications, resulting in software copyright registration (2022SR0252378)</li>
      <li>Contributed to deep learning models for leukemia diagnosis based on tongue image analysis</li>
      <li>Helped create machine learning algorithms for exosome feature analysis in hepatocellular carcinoma research, contributing to a paper published in Frontiers in Cell and Developmental Biology</li>
      <li><strong>Technologies:</strong> PyTorch, TensorFlow, OpenCV</li>
    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-users" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Student Team Leader, National Innovation Training Project</h3>
    <p><em>Wenzhou Business College</em><br>
    June 2022 - June 2023</p>
    <ul>
      <li>Led four other students in exploring attention mechanisms for enhancing YOLO models</li>
      <li>Implemented and tested self-attention module modifications, exploring methods to improve detection accuracy</li>
      <li>Contributed to securing 3 software copyrights and 1 patent application based on project outcomes</li>
      <li><strong>Technologies:</strong> PyTorch, YOLO, Computer Vision, OpenCV</li>
      <li><strong>Advisor:</strong> Prof. Siyang Zhang</li>
    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-building" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Intern</h3>
    <p><em>Zhejiang University Urban — Rural Planning & Design Institute Co., Ltd</em><br>
    Hangzhou, China | Sep 2025 - Apr 2026</p>
    <ul>
      <li>I worked on document processing and tools for coordinating multiple AI agents.</li>
      <li>My work covered document previews, text extraction with OCR and support for pausing and resuming review tasks.</li>

    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-project-diagram" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Enterprise Collaboration Project</h3>
    <p><em>Industry partner</em><br>
    2025</p>
    <ul>
      <li>Migrated CUDA‑based YOLOv8 training/inference pipeline to 8× Huawei Ascend 910B (NPU)</li>
      <li>Completed CANN/ACL adaptation and HCCL multi‑card training; fixed operator discrepancies and aligned accuracy</li>
      <li>Compared mAP across platforms and optimized data loading and graph execution; supported containerized deployment</li>
    </ul>
  </div>
</div>

---

## Publications

<div class="publications">
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Machine learning identifies exosome features related to hepatocellular carcinoma</h3>
    <p><strong>Journal:</strong> <em>Frontiers in Cell and Developmental Biology</em> (2022), 10, 1020415</p>
    <p><strong>Authors:</strong> Kai Zhu, Qiqi Tao, <strong>Jiatao Yan</strong>, Zhichao Lang, Xinmiao Li, Yifei Li, Congcong Fan, Zhengping Yu</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/10.3389/fcell.2022.1020415" target="_blank">10.3389/fcell.2022.1020415</a></p>
    <p class="contribution"><strong>Co-first author (third position)</strong>: Designed and implemented the ML analysis pipeline. Compared multiple algorithms (Random Forest, SVM‑RFE, LASSO) to identify and validate high‑value exosome biomarkers from high‑dimensional proteomics data.</p>
  </div>


  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Multi-omics and machine learning-driven CD8+ T cell heterogeneity score for head and neck squamous cell carcinoma</h3>
    <p><strong>Journal:</strong> <em>Molecular Therapy – Nucleic Acids</em> (2025), 36(1), 102413</p>
    <p><strong>Authors:</strong> Di He, Zhan Yang, Tian Zhang, Yaxian Luo, Lianjie Peng, <strong>Jiatao Yan</strong>, Tao Qiu, Jingyu Zhang, Luying Qin, Zhichao Liu, Mouyuan Sun</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/10.1016/j.omtn.2024.102413" target="_blank">10.1016/j.omtn.2024.102413</a></p>
    <p class="contribution">I used feature selection methods including LASSO to identify genes associated with prognosis in head and neck squamous cell carcinoma. The selected genes provided inputs for a score that characterizes heterogeneity among CD8+ T cells.</p>
  </div>

  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Using Multiomics and Machine Learning: Insights into Improving the Outcomes of Clear Cell Renal Cell Carcinoma via SRD5A3-AS1/hsa-let-7e-5p/RRM2 Axis</h3>
    <p><strong>Journal:</strong> <em>ACS Omega</em> (2025), 10(24), 25633–25647</p>
    <p><strong>Authors:</strong> Mouyuan Sun, Zhan Yang, Yaxian Luo, Luying Qin, Lianjie Peng, Chaoran Pan, <strong>Jiatao Yan</strong>, Tao Qiu, Yan Zhang</p>
    <p><strong>DOI：</strong> <a href="https://doi.org/10.1021/acsomega.5c01337" target="_blank">10.1021/acsomega.5c01337</a></p>
    <p class="contribution">I applied machine learning to select features from multi-omics data in clear cell renal cell carcinoma. I examined the prognostic value of the SRD5A3-AS1/hsa-let-7e-5p/RRM2 axis and contributed to the single-cell and spatial transcriptomic analyses.</p>
  </div>

  </div>

## Technical support

<div class="publications">
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>A multi-data fusion deep learning model for prognostic prediction in upper tract urothelial carcinoma</h3>
    <p><strong>Journal:</strong> <em>Frontiers in Oncology</em> (2025), 15, 1644250</p>
    <p><strong>Authors:</strong> Hongdi Sun, Siping Chen, Yongxing Bao, Fengyan You, Honghui Zhu, Xin Yao, Lianguo Chen, Jiangwei Miao, Fanggui Shao, Xiaomin Gao, Binwei Lin</p>
    <p><strong>DOI:</strong> <a href="https://doi.org/10.3389/fonc.2025.1644250" target="_blank">10.3389/fonc.2025.1644250</a></p>
    <p class="contribution">I provided technical support for the integration of multiphase CT images and clinical features and helped evaluate the model. I am not a listed author. I implemented the deep learning component that extracted image features from different phases of the CT scans.</p>
  </div>

</div>

---

## Software Copyrights & Patent Application

[Public software and registrations](/software/)

<div class="patents">
  <div class="patent-item">
    <h3><i class="fas fa-file-contract" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Patent Application</h3>
    <p><strong>Title:</strong> Smoking Behavior Recognition Camera and Determination Method</p>
    <p><strong>Application Number:</strong> 202310277784.1</p>
    <p><strong>Status:</strong> Application withdrawn</p>
    <p><strong>Inventors:</strong> Jiatao Yan, Siyang Zhang, Fangjun Kuang, Peichen Wang, Zhuzikai Zheng, Hao Jiang, Zhengtan Yang, Hanwen Bao, Chunqiu Xia</p>
    <p><strong>Summary:</strong> A method combining pose estimation for real-time smoking behavior detection in public spaces.</p>
  </div>

  <div class="software-copyrights">
    <h3><i class="fas fa-file-code" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>Software Copyrights</h3>
    <ul>
      <li>
        <strong>Medical Image Computing Software</strong> (2022SR0252378)<br>
        <em>Registered: April 2022</em><br>
      </li>
      <li>
        <strong>Human Skeleton Recognition Software</strong> (2022SR1258998)<br>
        <em>Registered: October 2022</em><br>
      </li>
      <li>
        <strong>Cigarette Recognition Software</strong> (2022SR1277520)<br>
        <em>Registered: October 2022</em><br>
      </li>
      <li>
        <strong>Smoking Behavior Detection Software</strong> (2022SR1277521)<br>
        <em>Registered: October 2022</em><br>
      </li>
    </ul>
  </div>
</div>

---

## Academic Achievements & Awards

I reviewed for IEEE SMC in 2025. [Academic service and awards](/service/)

<div class="achievements">

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Recod.ai/LUC · Scientific image forgery detection</h4>
      <p>Bronze Medal | Ranked 137/1,564 | Kaggle | 2026</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>ECG Image Digitization</h4>
      <p><strong>Bronze Medal</strong> | <strong>Ranked 97/1424</strong> | Top 7% | Kaggle Global Competition | 2026.01.23</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-trophy" style="font-size: 1.2em; color:rgb(184, 115, 51); margin-right: 0.5em;"></i>Stanford RNA 3D Folding Competition</h4>
      <p><strong>Ranked 338/1516</strong> | Top 22% | Kaggle Global Competition | 2025.09.25</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-wave-square" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Yale/UNC-CH - Geophysical Waveform Inversion</h4>
      <p><strong>Ranked 255/1365</strong> | Top 19% | Kaggle Global Competition | 2025.07.01</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-microscope" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>BYU - Locating Bacterial Flagellar Motors 2025</h4>
      <p><strong>Ranked 315/1136</strong> | Top 28% | Kaggle Global Competition | 2025.06.05</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Predict Calorie Expenditure</h4>
      <p><strong>Ranked 178/4316</strong> | Top 5% | Kaggle Competition | 2025.06.01</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Predict Podcast Listening Time</h4>
      <p><strong>Ranked 116/3310</strong> | Top 4% | Kaggle Competition | 2025.05.01</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-chart-line" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>HuBMAP + HPA Competition</h4>
      <p><strong>Ranked 441/1174</strong> | Top 38% | Kaggle Global Competition | 2022.09.23</p>
    </div>
  </div>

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
  <div class="project-entry">
    <h3><i class="fas fa-user-astronaut" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Reviewing figures in scientific documents</h3>
    <div class="project-details"><p>I worked on tools for finding potentially duplicated image regions in research documents and tracing them back to their source pages.</p><p>I worked on image extraction, similarity search, and visual overlays that let reviewers inspect candidate matches side by side.</p></div>
  </div>
  <div class="project-entry">
    <h3><i class="fas fa-user-astronaut" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Document review and multi-agent workflows</h3>
    <div class="project-details"><p>During my internship, I helped build a workflow for previewing documents, recognizing text and reviewing extracted passages.</p><p>I worked on linking extracted passages to the original document and on tools that let a reviewer pause a task and resume it later.</p></div>
  </div>
  <div class="project-entry">
    <h3><i class="fas fa-microscope" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Multimodal 3D Medical Image Segmentation</h3>
    <div class="project-details">
      <p>I worked on 3D segmentation of T2-weighted and diffusion-weighted MRI scans.</p>
      <ul>
        <li>Prepared NIfTI images and checked image alignment and segmentation masks</li>
        <li>Compared 3D U-Net and Swin UNETR</li>
        <li>In a separate CT project, I extracted features from multiple contrast phases</li>
        <li>I helped integrate CT features with clinical data and evaluate the model</li>
      </ul>
      <p><strong>Technologies:</strong> Python, Deep Learning, 3D Segmentation, Multimodal Fusion, NiBabel, MONAI</p>


    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-disease" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Disease Detection Using Deep Learning</h3>
    <div class="project-details">
      <p>Developed deep learning models for automated disease detection and classification from medical imaging data, with a focus on diabetic foot ulcer detection. </p>
      <ul>
        <li>Implemented and compared multiple YOLOv8 architecture variants enhanced with advanced attention mechanisms (GAM, CBAM, ECA, CoordAtt) for precise localization of diabetic wounds in clinical images</li>
        <li>Designed and evaluated custom YOLOv8 architectures integrating novel upsampling techniques including CARAFE and DySample for improved feature map resolution</li>
        <li>Developed innovative triplet-based loss functions and Inner-CIoU mechanisms to enhance detection accuracy for wounds of varying sizes and appearances</li>
        <li>Employed dynamic convolution techniques to adaptively capture wound features across diverse clinical settings and lighting conditions</li>
        <li>Constructed and curated specialized datasets of diabetic foot ulcers for training and comprehensive validation</li>
        <li>Compared detection accuracy and inference speed across YOLOv8 variants</li>
        <li>Implemented model explainability techniques to visualize feature importance and attention maps for clinical interpretation</li>
      </ul>
      <p><strong>Technologies:</strong> PyTorch, YOLO, Attention Mechanisms (GAM/CBAM/ECA), Custom Loss Functions, Feature Upsampling Techniques, Dynamic Convolutions</p>
      <p><strong>Date:</strong> August 2024</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-shield-alt" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Twitter Quality and Spam Detection System</h3>
    <div class="project-details">
      <p>Developed an advanced machine learning system for Twitter content quality assessment and spam detection, achieving over 88% accuracy in distinguishing between legitimate tweets and spam content. </p>
      <ul>
        <li>Implemented comprehensive data preprocessing techniques for Twitter data, including text normalization, feature extraction, and handling of missing values</li>
        <li>Engineered complex features by combining user metrics (follower count, following count) and behavioral patterns to enhance classification performance</li>
        <li>Applied sentiment analysis and content analysis techniques to identify quality patterns in tweets</li>
        <li>Developed and compared multiple machine learning models to optimize classification accuracy</li>
        <li>Created data visualizations to communicate findings and identify key patterns in Twitter content quality assessment</li>
      </ul>
      <p><strong>Technologies:</strong> Python, NLTK, scikit-learn, Pandas, Matplotlib, Seaborn</p>
      <p><strong>Date:</strong> August 2024</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-home" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Airbnb Price Analysis and Prediction System</h3>
    <div class="project-details">
      <p>Developed a comprehensive data analysis and machine learning system to predict Airbnb listing prices in New York City based on various property features and location data. </p>
      <ul>
        <li>Performed extensive exploratory data analysis on NYC Airbnb dataset with over 48,000 listings, creating visualizations to reveal pricing patterns across neighborhoods</li>
        <li>Implemented geospatial analysis to visualize property distribution and identify high-value areas using Python GIS libraries</li>
        <li>Engineered relevant features by transforming categorical variables and creating new metrics to better capture pricing factors</li>
        <li>Developed a RandomForest regression model to predict continuous listing prices with optimized hyperparameters</li>
        <li>Created a classification model to categorize listings into price brackets</li>
        <li>Built interactive visualizations to help hosts and travelers understand pricing determinants in the NYC short-term rental market</li>
      </ul>
      <p><strong>Technologies:</strong> Python, Pandas, Scikit-learn, GeoPandas, Matplotlib, Seaborn, RandomForest</p>
      <p><strong>Date:</strong> January 2024</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-comment" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Airline Sentiment Analysis System</h3>
    <div class="project-details">
      <p>Learning to analyze airline customer sentiment from Twitter data using natural language processing techniques. <a href="https://github.com/M0M0KO/airline-sentiment" target="_blank"><i class="fab fa-github"></i> GitHub</a></p>
      <ul>
        <li>Studying text preprocessing methods for social media data (handling hashtags, mentions, emojis, URLs)</li>
        <li>Learning about different feature extraction approaches including TF-IDF vectorization and N-gram analysis</li>
        <li>Working with various classification models and comparing their performance</li>
        <li>Practicing error analysis to understand patterns in misclassified tweets</li>
        <li>Creating visualizations using Matplotlib, Seaborn, and Plotly to understand sentiment trends</li>
      </ul>
      <p><strong>Technologies:</strong> Python, NLTK, spaCy, scikit-learn, Pandas, Matplotlib, Seaborn, Plotly, WordCloud</p>
      <p><strong>Date:</strong> December 2023</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-smoking" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Smoking Behavior Detection System</h3>
    <div class="project-details">
      <p>Undergraduate thesis project combining YOLO object detection with MediaPipe skeletal tracking to accurately identify and classify smoking gestures in video streams. </p>
      <ul>
        <li>Utilized YOLO object detection to identify cigarettes and related objects in video footage</li>
        <li>Implemented MediaPipe for real-time skeletal tracking and pose estimation</li>
        <li>Designed algorithms to recognize characteristic smoking hand-to-mouth gesture patterns</li>
      </ul>
      <p><strong>Technologies:</strong> YOLO, MediaPipe, Pose Estimation, Action Recognition, PyTorch, OpenCV</p>
      <p><strong>Date:</strong> April 2023</p>
      <p><strong>Outcomes:</strong> Patent application (202310277784.1), 3 software copyrights, thesis received outstanding evaluation</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-heartbeat" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Heart Disease Prediction System</h3>
    <div class="project-details">
      <p>Learning to analyze health indicators for heart disease prediction using machine learning approaches. <a href="https://github.com/M0M0KO/heart-disease-prediction" target="_blank"><i class="fab fa-github"></i> GitHub</a></p>
      <ul>
        <li>Working with health metrics from the CDC's BRFSS survey dataset</li>
        <li>Learning about feature selection and preprocessing for health indicators</li>
        <li>Studying both traditional machine learning models and deep learning approaches</li>
        <li>Practicing model evaluation using cross-validation and performance metrics</li>
        <li>Creating visualizations to understand relationships between health factors</li>
      </ul>
      <p><strong>Technologies:</strong> Python, TensorFlow 2.11.0, scikit-learn, Pandas, NumPy, Matplotlib, Seaborn</p>
      <p><strong>Date:</strong> May 2022</p>
    </div>
  </div>

</div>

---

## Research Interests

I study disorders of consciousness, computational neuroscience and brain–computer interfaces. [Research questions and projects](/projects/#area-1)

<div class="research-interests">
  <div class="interest-area">
    <h3><i class="fas fa-brain" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>Medical Artificial Intelligence</h3>
    <ul>
      <li>Learning deep learning methods for medical image analysis and disease diagnosis</li>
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
      <li>Curious about emergent behaviors and collective intelligence</li>
      <li>Learning the foundations of multi-agent AI systems</li>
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
        <li>DevCloud Summer Training Camp (Huawei)</li>
        <li>Python for AI Development (Shandong University)</li>
        <li>Deep Learning Fundamentals (Shandong University)</li>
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
