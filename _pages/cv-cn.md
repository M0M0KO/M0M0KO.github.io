---
layout: archive
section: cv
title: "个人简历"
permalink: /cn/cv/
author_profile: true
lang: zh-CN
redirect_from: ["/cn/resume", "/cn/resume/"]
---

{% if jekyll.environment == 'print' %}
{% include academic/context.html %}
{% include academic/cv.html %}
{% else %}
{% include base_path %}

<div style="text-align: center; margin-bottom: 1.5em;">
  <p style="font-size: 1.1em; color: var(--global-text-color); font-style: italic; max-width: 800px; margin: 0 auto;">
杭州师范大学基础医学院 | 生物学博士研究生（神经生物学方向）
  </p>

  <div class="download-button">
    <a href="{{ base_path }}/files/CV-cn.pdf" class="btn btn-primary"><i class="fas fa-download"></i> 下载简历 (PDF)</a>
  </div>
</div>

---

## 教育背景

<div class="education">
  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>生物学博士研究生</h3>
    <p><em>{{ site.data.profile.education[0].place[1] }}</em><br>
    中国杭州 | 2026年9月 – 至今</p>
    <ul>
      <li><strong>研究方向：</strong> 神经生物学，主要研究意识障碍、计算神经科学与脑机接口。</li>
      <li><strong>实验室：</strong> 浙江－比利时意识障碍联合实验室</li>
      <li><strong>导师：</strong> 狄海波教授、Steven Laureys 教授</li>
    </ul>
  </div>

  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>人工智能与自适应系统硕士（Distinction）</h3>
    <p><em>{{ site.data.profile.education[1].place[1] }}</em><br>
    中国杭州 | 2024年9月 – 2026年1月</p>
    <ul>
      <li><strong>研究方向：</strong> 医学影像表征学习。我尝试把物理模型引入变分自编码器（VAE），分析潜变量如何反映解剖结构、个体差异和时间变化。</li>
      <li><strong>导师：</strong> Temitayo Olugbade 助理教授、Peter Wijeratne 助理教授（萨塞克斯大学），谢满德教授（浙江工商大学）</li>
      <li><strong>毕业论文：</strong> <em lang="en">Disentangling physics, anatomical, time, and identity information in latent variables of medical images</em>（阿尔茨海默病相关医学影像的可解释表征学习）</li>
      <li><strong>综合平均分：</strong> 79</li>
      <li><strong>核心课程：</strong> 动物与机器中的智能、智能系统技术、图像处理、自然语言处理、机器学习</li>
      <li><strong>校内经历：</strong> 班委</li>
    </ul>
  </div>

  <div class="education-entry">
    <h3><i class="fas fa-graduation-cap" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>计算机科学与技术（工学学士）</h3>
    <p><em>{{ site.data.profile.education[2].place[1] }}</em><br>
    中国温州 | 2019年9月 – 2023年6月</p>
    <ul>
      <li><strong>论文导师：</strong> 匡芳君教授</li>
      <li><strong>毕业论文：</strong> 《基于深度学习和骨架框架的吸烟行为检测》</li>
      <li><strong>GPA：</strong> 3.41/5.0（84.7/100）</li>
      <li><strong>相关课程：</strong> 数据结构与算法、Python 编程、数据分析、机器学习</li>
      <li><strong>校内经历：</strong> 学生会干事、校级社团社长</li>
    </ul>
  </div>
</div>

---

## 项目与实习经历

<div class="experience">
  <div class="experience-entry">
    <h3><i class="fas fa-flask" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>健脑桥团队 · 全球脑机接口 × 医保创新场景大赛</h3>
    <p>功能康复与智能照护赛道 · 决赛三等奖 | 2026</p>
    <ul><li>团队联系人 · 学生成员排名第一</li><li>我参与设计操作界面和刺激呈现流程，编写代码记录刺激事件及时间标记，并参与任务结束后的解码结果展示、系统调试和技术文档撰写。</li></ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-building" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>实习生</h3>
    <p><em>浙江大学城乡规划设计研究院有限公司</em><br>
    中国杭州 | 2025年9月 - 2026年4月</p>
    <ul>
      <li>我参与开发文档预览、格式转换和 OCR 文字识别功能，将提取的条款与原文页码和段落关联。审阅人可以回到原文核对内容，也可以暂停任务，稍后继续。</li>
      <li>我参与搭建基于 LangChain 的多智能体系统，将信息提取、工具调用、计算和结果汇总分配给不同角色，并跟踪各步骤的依赖关系和执行状态。</li>
    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-project-diagram" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>政企合作 · 目标检测模型跨硬件迁移</h3>
    <p><em>企业合作</em><br>
    2025年</p>
    <ul>
      <li>将 YOLOv8 的训练与推理流程从 CUDA 迁移到昇腾平台，适配算子并调试多卡训练</li>
      <li>核对算子差异并比较迁移前后的 mAP，优化训练数据读取和图模式执行</li>
      <li>参与容器化部署与运行调试</li>
    </ul>
  </div>
  <div class="experience-entry">
    <h3><i class="fas fa-users" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>学生团队负责人，国家级大学生创新训练项目</h3>
    <p><em>温州商学院</em><br>
    2022年6月 - 2023年6月</p>
    <ul>
      <li>我负责“烟视感”人工智能吸烟识别项目，与另外 4 名同学合作，探索使用注意力机制增强YOLO模型</li>
      <li>尝试实现并测试自注意力模块修改方案，探索提高检测准确性的方法</li>
      <li>与团队共同登记 3 项软件著作权，并提交 1 项发明专利申请</li>
      <li><strong>技术：</strong> PyTorch, YOLO, 计算机视觉, OpenCV</li>
      <li><strong>指导教师：</strong> 张思扬教授</li>
    </ul>
  </div>

  <div class="experience-entry">
    <h3><i class="fas fa-flask" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>科研实习与合作</h3>
    <p><em>温州医科大学附属第一医院 - 肝胆胰外科实验室</em><br>
    中国温州 | 正式实习：2022 年 9 月至 2023 年 1 月</p>
    <ul>
      <li>我在正式实习前就开始与实验室合作，参与医学图像预处理软件开发和临床研究中的机器学习分析。医院于 2022 年 2 月登记了该软件（2022SR0252378）。实习结束后，我继续参与合作论文的相关工作。</li>
      <li>参与基于舌象分析的白血病诊断深度学习模型开发</li>
      <li>协助创建肝细胞癌研究中的外泌体特征分析机器学习算法</li>
      <li><strong>技术：</strong> PyTorch, TensorFlow, OpenCV</li>
    </ul>
  </div>
</div>

---

## 已发表论文

<div class="publications">
  {% assign article = site.publications | where: "order", 3 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>期刊：</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>作者：</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI：</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[1] }}</p>
  </div>

  {% assign article = site.publications | where: "order", 2 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>期刊：</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>作者：</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI：</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[1] }}</p>
  </div>

  {% assign article = site.publications | where: "order", 1 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>期刊：</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>作者：</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI：</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[1] }}</p>
  </div>

  </div>

## 预印本

<div class="publications">
  {% assign preprints = site.publications | where: "kind", "preprint" %}
  {% for article in preprints %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" aria-hidden="true"></i> <a href="{{ article.paperurl }}">{{ article.title | escape }}</a></h3>
    <p>{{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }} · <em>{{ article.venue }}</em> ({{ article.year }}) · DOI: <a href="https://doi.org/{{ article.doi }}">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[1] }}</p>
  </div>
  {% endfor %}
</div>

## 技术支持（未署名）
{: #技术支持}

<div class="publications">
  {% assign article = site.publications | where: "order", 4 | first %}
  <div class="paper">
    <h3><i class="fas fa-file-alt" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>{{ article.title | escape }}</h3>
    <p><strong>期刊：</strong> <em>{{ article.venue }}</em> ({{ article.year }}), {{ article.volume }}</p>
    {% include academic/journal-metrics.html doi=article.doi %}
    <p><strong>作者：</strong> {{ article.authors | replace: 'Jiatao Yan', '<strong>Jiatao Yan</strong>' }}</p>
    <p><strong>DOI：</strong> <a href="https://doi.org/{{ article.doi }}" target="_blank">{{ article.doi }}</a></p>
    <p class="contribution">{{ article.contribution[1] }}</p>
  </div>

</div>


---

## 软件著作权与发明专利

[公开代码与软件登记](/cn/software/)

<div class="patents">
  <div class="patent-item">
    <h3><i class="fas fa-file-contract" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>专利申请</h3>
    {% include academic/patent-record.html %}
  </div>

  <div class="software-copyrights">
    <h3><i class="fas fa-file-code" style="font-size: 1.2em; margin-right: 0.5em; color: var(--global-text-color);"></i>软件著作权</h3>
    <p>我参与开发了以下 4 项软件，负责撰写和提交软件著作权登记材料，4 项均已完成登记。医学图像计算软件的著作权归温州医科大学附属第一医院所有，其余 3 项由我与温州商学院等共同持有。</p>
    <ul>
      {% for row in site.data.profile.copyrights %}
      <li>
        <strong>{{ row[4] }}</strong> ({{ row[0] }})<br>
        <em>登记日期：{{ row[3] }}</em><br>
      </li>
      {% endfor %}
    </ul>
  </div>
</div>

---

## 学术成果与奖项

<div class="achievements">
  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-user-check" aria-hidden="true" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i><a href="/cn/service/#service">{{ site.data.profile.service[0].note[1] }} (SMC)</a></h4>
      <p><strong>审稿人</strong> | {{ site.data.profile.service[0].dates[1] }}</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-trophy" aria-hidden="true" style="color: #4285F4;"></i> {{ site.data.profile.awards[0].title[1] }}</h4>
      <p>{{ site.data.profile.awards[0].note[1] }} | 2026</p>
    </div>
  </div>

  {% include academic/cv-competitions.html lang_index=1 %}

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-medal" style="font-size: 1.2em; color: #CD7F32; margin-right: 0.5em;"></i>第18届"挑战杯"大学生竞赛</h4>
      <p><strong>铜牌</strong> | 浙江省级 | 2023年5月</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-award" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>第4届全国"传智杯"IT技能竞赛</h4>
      <p><strong>省级优秀奖</strong> | 浙江省 | 2021年12月</p>
    </div>
  </div>

  <div class="achievement-item">
    <div class="achievement-content">
      <h4><i class="fas fa-award" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>2023年温州计算机学会学生会员创新创业奖</h4>
      <p><strong>三等奖</strong> | 温州 | 2024年4月</p>
    </div>
  </div>
</div>

---

## 项目经历

<div class="projects">
  {% assign project = site.data.profile.projects | where: "id", "documents" | first %}
  <div class="project-entry">
    <h3><i class="fas fa-{{ site.data.project_icons["documents"] }}" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>文档审查与多智能体协作</h3>
    <div class="project-details">
      <p>我参与开发文档预览、格式转换和 OCR 文字识别功能，将提取的条款与原文页码和段落关联。审阅人可以回到原文核对内容，也可以暂停任务，稍后继续。</p>
      <p>我参与搭建基于 LangChain 的多智能体系统，将信息提取、工具调用、计算和结果汇总分配给不同角色，并跟踪各步骤的依赖关系和执行状态。</p>
      <p><strong>时间：</strong> {{ project.dates[1] }}</p>
    </div>
  </div>
  <div class="project-entry">
    <h3><i class="fas fa-microscope" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>多模态3D医学图像分割</h3>
    <div class="project-details">
      <p>开发多模态3D医学图像分割系统，整合T2加权成像和扩散加权成像(DWI)数据，实现多种深度学习架构对比研究。</p>
      <ul>
        <li>实现多模态医学影像数据处理，包括NIfTI格式处理、强度归一化和多掩码合并</li>
        <li>开发实现3D分割架构：3D U-Net、Swin-UNETR(基于Transformer)、TransUNet和DeepLabV3Plus</li>
        <li>建立数据匹配系统，处理T2和DWI影像的时间和空间对齐</li>
        <li>设计3D体积到2D切片的转换流程，支持不同深度学习框架的数据格式要求</li>
      </ul>
      <p><strong>使用的技术：</strong> Python, PyTorch, NiBabel, MONAI, 3D分割, Transformer架构, 多模态融合, NumPy</p>
      <p><strong>时间：</strong> 2025年4月</p>

    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-disease" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>基于深度学习的疾病检测系统</h3>
    <div class="project-details">
      <p>我比较了不同 YOLOv8 模型在照片中定位糖尿病足溃疡的表现。</p>
      <ul>
        <li>实现多种注意力机制(GAM、CBAM、ECA、CoordAtt、TripletAttention)增强YOLOv8架构的特征提取能力</li>
        <li>比较 CARAFE、DySample 和动态卷积对小目标定位的影响</li>
        <li>设计基于三元组损失、Inner-CIoU和Focus Loss的自定义损失函数，优化医学图像中的目标检测性能</li>
        <li>建立实验框架，比较不同模型变体在糖尿病足溃疡图像数据集上的检测表现</li>
      </ul>
      <p><strong>使用的技术：</strong> PyTorch, YOLOv8, 注意力机制, 动态卷积, 自定义损失函数, 上采样技术, 医学图像处理</p>
      <p><strong>时间：</strong> 2024年8月</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-shield-alt" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Twitter质量与垃圾信息检测系统</h3>
    <div class="project-details">
      <p>我比较了朴素贝叶斯和双层 LSTM 在推文垃圾信息识别中的表现。</p>
      <ul>
        <li>处理包含11,968条推文的数据集，进行文本预处理和特征工程</li>
        <li>创建复合特征：关注者关注比率、每关注者行动数等用户行为指标，结合TF-IDF文本特征</li>
        <li>实现朴素贝叶斯分类器（网格搜索优化）和双层LSTM深度学习模型进行垃圾信息检测</li>
        <li>通过交叉验证比较模型，结合 ROC 曲线和混淆矩阵分析不同阈值下的分类错误</li>
      </ul>
      <p><strong>使用的技术：</strong> Python, TensorFlow/Keras, LSTM, TF-IDF, NLTK, scikit-learn, Pandas, Matplotlib, Seaborn, WordCloud</p>
      <p><strong>时间：</strong> 2024年8月</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-home" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>Airbnb价格分析与预测系统</h3>
    <div class="project-details">
      <p>我根据房型、位置等信息预测纽约市 Airbnb 房源的价格。</p>
      <ul>
        <li>分析纽约市约 4.9 万条 Airbnb 房源记录，创建热力图和地理空间可视化查看价格分布模式</li>
        <li>使用GeoPandas和Contextily进行地理空间分析，结合NYC社区边界数据可视化房源分布和价格热点区域</li>
        <li>实现两种预测方法：RandomForest回归模型和Keras深度神经网络（双隐层架构）进行价格预测</li>
        <li>用均方根误差（RMSE）和平均绝对误差（MAE）比较两种模型的价格预测误差</li>
      </ul>
      <p><strong>使用的技术：</strong> Python, Pandas, Scikit-learn, Keras/TensorFlow, GeoPandas, Contextily, Matplotlib, Seaborn, RandomForest</p>
      <p><strong>时间：</strong> 2024年1月</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-comment" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>航空公司情感分析系统</h3>
    <div class="project-details">
      <p>我将航空服务评论分为正面、负面和中性三类，比较两种文本分类方法。<a href="https://github.com/M0M0KO/airline-sentiment" target="_blank"><i class="fab fa-github"></i> GitHub</a></p>
      <ul>
        <li>为Twitter数据设计文本预处理流程（去除标签、提及、表情符号、URL，词元化处理）</li>
        <li>实现两种不同的方法：基于CountVectorizer的朴素贝叶斯分类器和基于LSTM的深度学习模型</li>
        <li>构建双层LSTM网络架构，包含300维词嵌入层、128和64神经元的LSTM层、Dropout正则化和早停机制</li>
        <li>使用词云、ROC曲线、混淆矩阵等可视化技术分析情感分布和模型性能</li>
      </ul>
      <p><strong>使用的技术：</strong> Python, TensorFlow/Keras, LSTM, 词嵌入, scikit-learn, NLTK, Pandas, Matplotlib, Seaborn, Plotly, WordCloud</p>
      <p><strong>时间：</strong> 2023年12月</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-smoking" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>吸烟行为检测系统</h3>
    <div class="project-details">
      <p>本科毕业设计中，我结合 YOLO 目标检测和 MediaPipe 姿态跟踪，识别视频中的吸烟动作。</p>
      <ul>
        <li>使用YOLO目标检测技术在视频中识别香烟和相关物体</li>
        <li>使用MediaPipe进行实时骨架跟踪和姿态估计</li>
        <li>跟踪手部靠近嘴部的动作，并结合香烟位置判断吸烟行为</li>
      </ul>
      <p><strong>使用的技术：</strong> YOLO, MediaPipe, 姿态估计, 动作识别, PyTorch, OpenCV</p>
      <p><strong>时间：</strong> 2023年4月</p>
      <p><strong>成果：</strong> 专利申请(202310277784.1)，3项软件著作权，论文获得优秀毕业论文</p>
    </div>
  </div>

  <div class="project-entry">
    <h3><i class="fas fa-heartbeat" style="font-size: 1.2em; color: #4285F4; margin-right: 0.5em;"></i>基于健康调查的自报心脏病史分类</h3>
    <div class="project-details">
      <p>使用美国 CDC 的 BRFSS 健康调查数据，分析健康指标与自报心脏病史之间的关系。<a href="https://github.com/M0M0KO/heart-disease-prediction" target="_blank"><i class="fab fa-github"></i> GitHub</a></p>
      <ul>
        <li>对包含各种健康指标和人口统计信息的数据集进行探索性分析</li>
        <li>通过特征选择和工程方法，筛选与自报心脏病史相关的特征</li>
        <li>实现和比较多种分类算法，包括K-近邻、支持向量机、随机森林和朴素贝叶斯</li>
        <li>通过交叉验证比较不同参数设置下的分类表现</li>
        <li>创建可视化来理解健康因素之间的关系</li>
      </ul>
      <p><strong>使用的技术：</strong> Python, TensorFlow 2.11.0, scikit-learn, Pandas, NumPy, Matplotlib, Seaborn</p>
      <p><strong>时间：</strong> 2022年5月</p>
    </div>
  </div>
</div>

---

## 研究兴趣

我主要研究意识障碍、计算神经科学和脑机接口。[研究方向](/cn/research/) · [项目经历](/cn/projects/)

<div class="research-interests">
  <div class="interest-area">
    <h3><i class="fas fa-brain" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>医学人工智能</h3>
    <ul>
      <li>比较深度学习模型在医学影像分类与分割任务中的表现</li>
      <li>多模态临床数据整合和特征提取</li>
      <li>探索临床应用的计算机辅助诊断系统</li>
    </ul>
  </div>

  <div class="interest-area">
    <h3><i class="fas fa-robot" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>具身智能</h3>
    <ul>
      <li>研究机器人如何通过与世界的物理交互产生智能</li>
      <li>探索具身智能体中感知与行动的联系</li>
      <li>学习机器人应用中的强化学习</li>
    </ul>
  </div>

  <div class="interest-area">
    <h3><i class="fas fa-eye" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>计算机视觉</h3>
    <ul>
      <li>基于注意力的目标检测架构</li>
      <li>人体姿态估计和行为识别</li>
      <li>实际应用的视觉特征提取</li>
    </ul>
  </div>

  <div class="interest-area">
    <h3><i class="fas fa-users" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>多智能体系统</h3>
    <ul>
      <li>理解多个智能体如何协同工作</li>
      <li>分析个体行为如何影响群体决策</li>
      <li>关注多智能体之间的信息共享与任务分配</li>
    </ul>
  </div>
</div>

---

## 技术技能

<div class="skills-section">
  <div class="skills-grid">
    <div class="skill-category">
      <h3><i class="fas fa-code" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>编程语言</h3>
      <ul>
        <li>Python</li>
        <li>C, Java, SQL</li>
        <li>C#, JavaScript, Vue</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-brain" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>人工智能与机器学习</h3>
      <ul>
        <li><strong>框架：</strong> PyTorch, TensorFlow</li>
        <li><strong>领域：</strong> 计算机视觉, 深度学习, 强化学习</li>
        <li><strong>技术：</strong> CNN, 注意力机制, 迁移学习</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-tools" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>开发工具</h3>
      <ul>
        <li><strong>版本控制：</strong> Git, GitHub</li>
        <li><strong>文档：</strong> LaTeX, Markdown</li>
        <li><strong>环境：</strong> Linux, Jupyter, Docker</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-chart-bar" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>数据分析</h3>
      <ul>
        <li><strong>库：</strong> NumPy, Pandas, SciPy</li>
        <li><strong>可视化：</strong> Matplotlib, Seaborn, Plotly</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-language" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>语言</h3>
      <ul>
        <li><strong>中文：</strong> 母语</li>
        <li><strong>英语：</strong> 雅思 6.0（听力 6.5 / 阅读 6.5 / 写作 5.5 / 口语 6.0）；CET-6 467</li>
      </ul>
    </div>

    <div class="skill-category">
      <h3><i class="fas fa-certificate" style="font-size: 1.2em; margin-right: 0.5em; color: #4285F4;"></i>证书</h3>
      <ul>
        <li>华为云 DevCloud 暑期训练赛 · 北京站（2021）</li>
        <li>Python 编程入门和数据可视化项目实战（山东大学，2022）</li>
        <li>人工智能通识课：从零基础入门到 EasyDL 项目实战（山东大学，2022）</li>
        <li>深度学习基础（山东大学，2022）</li>
      </ul>
    </div>
  </div>
</div>

---

## 参考信息

<div class="references">
  <p>可根据需要提供专业和学术参考信息。</p>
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
