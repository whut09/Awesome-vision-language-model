# Awesome Vision-Language Models

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Update](https://img.shields.io/github/last-commit/whut09/Awesome-vision-language-model)

A curated list of peer-reviewed vision-language model (VLM) papers from major
conferences, organized by model development, reasoning, efficiency, grounding,
video understanding, reliability, safety, benchmarks, and applications.

<!-- OVERVIEW:START -->
> **Last updated: 2026-12-04** · [Full changelog](CHANGELOG.md)

| Metric | Value |
|:---|:---|
| Total papers | **2,596** |
| With open-source code | **88** |
| Papers by year | **2026** 1456 · **2025** 938 · **2024** 171 · **2023** 11 |
| Papers by venue | CVPR 436 · NeurIPS 419 · EMNLP 366 · ACL 359 · ICLR 341 · ECCV 263 · ICML 260 · ICCV 151 · AAAI 1 |

**Recent updates**

| Date | Update |
|:---|:---|
| 2026-12-04 | NeurIPS 2026: +244 papers (42 with code) · README layout + changelog |
| 2026-11-12 | ACL / EMNLP 2024–2026: +719 papers |
| 2026-10-09 | ICLR / ECCV / ICML 2026: +593 papers |

<!-- OVERVIEW:END -->

## Table of Contents

- [Paper List](#paper-list)
  - [Multimodal Architecture and Training](#multimodal-architecture-and-training)
  - [Pre-training, Alignment, and Adaptation](#pre-training-alignment-and-adaptation)
  - [Reasoning, Inference, and Test-Time Scaling](#reasoning-inference-and-test-time-scaling)
  - [Efficient VLMs and Deployment](#efficient-vlms-and-deployment)
  - [Grounding, Spatial, and Pixel Understanding](#grounding-spatial-and-pixel-understanding)
  - [Video, Temporal, and 4D Understanding](#video-temporal-and-4d-understanding)
  - [Hallucination Mitigation and Faithfulness](#hallucination-mitigation-and-faithfulness)
  - [Safety, Security, Privacy, and Robustness](#safety-security-privacy-and-robustness)
  - [Evaluation and Benchmarks](#evaluation-and-benchmarks)
  - [Domain-Specific VLMs and Applications](#domain-specific-vlms-and-applications)
- [Changelog](CHANGELOG.md)
- [Changelog](CHANGELOG.md)
- [Changelog](CHANGELOG.md)
- [Changelog](CHANGELOG.md)
- [Changelog](CHANGELOG.md)
- [Contributing](#contributing)
- [License](#license)

## Paper List

The list focuses on papers published at CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML,
ACL, EMNLP, and AAAI. Preprint links are used when they are the most stable
public version of an accepted paper.

<!-- PAPER_TABLES:START -->
### Multimodal Architecture and Training
_(570 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | EMNLP | **(How) Do MLLMs Report Bistable Images Like Humans?** | [[paper](https://aclanthology.org/2026.emnlp-main.1744/)] | — |
| 2026 | NeurIPS | **A Closer Look at Dynamic Scene Graph Generation in the Era of Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/151784)] | — |
| 2026 | ICLR | **A Comprehensive Information-Decomposition Analysis of Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011370)] | — |
| 2026 | CVPR | **A More Word-like Image Tokenization for MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_A_More_Word-like_Image_Tokenization_for_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **ActiveScope: Actively Seeking and Correcting Perception for MLLMs** | [[paper](https://proceedings.mlr.press/v306/wang26h.html)] | — |
| 2026 | ACL | **AICA-Bench: Holistically Examining the Capabilities of VLMs in Affective Image Content Analysis** | [[paper](https://aclanthology.org/2026.findings-acl.661/)] | — |
| 2026 | NeurIPS | **Aligning MLLMs with the Latent Structure of Human Cognition via Behavior-Derived Semantic Dimensions** | [[paper](https://neurips.cc/virtual/2026/poster/152778)] [[code](https://github.com/ening-open/cogalign)] | — |
| 2026 | EMNLP | **An Image Is Worth Ten Thousand Words: Verbose-Text Induction Attacks on VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1496/)] | — |
| 2026 | ECCV | **Anchored, Not Graded: How Vision-Language Models Fail at Slant-from-Texture Perception** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4561)] | — |
| 2026 | ICML | **Are VLMs Seeing or Just Saying? Uncovering the Illusion of Visual Re-examination** | [[paper](https://proceedings.mlr.press/v306/shi26ad.html)] | — |
| 2026 | ECCV | **ATOMIC: A Domain-Specific Vision-Language Model for Transmission Electron Microscopy** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5128)] | — |
| 2026 | CVPR | **Authorize-on-Demand: Dynamic Authorization with Legality-Aware Intellectual Property Protection for VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Authorize-on-Demand_Dynamic_Authorization_with_Legality-Aware_Intellectual_Property_Protection_for_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Autoregressive Semantic Visual Reconstruction Helps VLMs Understand Better** | [[paper](https://aclanthology.org/2026.findings-acl.1900/)] | — |
| 2026 | CVPR | **AutoTraces: Autoregressive Trajectory Forecasting via Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_AutoTraces_Autoregressive_Trajectory_Forecasting_via_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **AVA: Attentive VLM Agent for Mastering StarCraft II** | [[paper](https://aclanthology.org/2026.findings-acl.208/)] | — |
| 2026 | ICML | **AVI-Bench: Toward Human-like Audio-Visual Intelligence of Omni-MLLMs** | [[paper](https://proceedings.mlr.press/v306/wang26ks.html)] | — |
| 2026 | NeurIPS | **BalCapRL : A Balanced Framework for RL-Based MLLM Image Captioning** | [[paper](https://neurips.cc/virtual/2026/poster/149366)] | — |
| 2026 | ICLR | **Bee: A High-Quality Corpus and Full-Stack Suite to Unlock Advanced Fully Open MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010295)] | — |
| 2026 | ACL | **Believing without Seeing: Quality Scores for Contextualizing Vision-Language Model Explanations** | [[paper](https://aclanthology.org/2026.acl-long.673/)] | — |
| 2026 | CVPR | **Beyond Layer-Wise Merging: Chain-of-Merging for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Beyond_Layer-Wise_Merging_Chain-of-Merging_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Beyond Prediction: Steering VLM Agents with Retrospective World Modeling** | [[paper](https://neurips.cc/virtual/2026/poster/155042)] | — |
| 2026 | NeurIPS | **Beyond Scalar Distances: Semantic Attribute Gradients from Frozen MLLMs for Visual Embeddings** | [[paper](https://neurips.cc/virtual/2026/poster/153671)] | — |
| 2026 | CVPR | **Beyond Sequential Tools: A Unified VLM Agent System for Photographic Post-Processing via Dynamic Multi-Expert Fusion** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiong_Beyond_Sequential_Tools_A_Unified_VLM_Agent_System_for_Photographic_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Beyond Static Vision: Scene Dynamic Field Unlocks Intuitive Physics Understanding in Multi-modal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010991)] | — |
| 2026 | NeurIPS | **Beyond the Linear Separability Ceiling: Aligning Representations in VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/156758)] | — |
| 2026 | NeurIPS | **BlendCast: Teaching Vision-Language Model to Anticipate Member Skill in Weather Ensembles** | [[paper](https://neurips.cc/virtual/2026/poster/149073)] | — |
| 2026 | ICLR | **Bootstrapping MLLM for Weakly‑Supervised Class‑Agnostic Object Counting** | [[paper](https://iclr.cc/virtual/2026/poster/10009584)] | — |
| 2026 | ICML | **BVS: Bayesian Visual Search with Multimodal Large Language Model for Fine-grained Perception** | [[paper](https://proceedings.mlr.press/v306/li26eo.html)] | — |
| 2026 | NeurIPS | **C3H: Compression-to-Consensus Criteria Hijacking in Multimodal LLM Recommender Systems** | [[paper](https://neurips.cc/virtual/2026/poster/152807)] | — |
| 2026 | EMNLP | **Can Retrieval Heads See Images? Multimodal Retrieval Heads in Long-Context Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1264/)] | — |
| 2026 | ICML | **Can Vision Language Models Learn Intuitive Physics from Interaction?** | [[paper](https://proceedings.mlr.press/v306/schulze-buschoff26a.html)] | — |
| 2026 | ICLR | **Can Vision-Language Models Answer Face to Face Questions in the Real-World?** | [[paper](https://iclr.cc/virtual/2026/poster/10010345)] | — |
| 2026 | EMNLP | **Can Vision-Language Models Solve the Shell Game?** | [[paper](https://aclanthology.org/2026.emnlp-main.1987/)] | — |
| 2026 | ACL | **Can VLMs Predict Future States? Bootstrapping World Models from Inverse Dynamics** | [[paper](https://aclanthology.org/2026.findings-acl.1772/)] | — |
| 2026 | ACL | **CARES: Context-Aware Resolution Selector for VLMs** | [[paper](https://aclanthology.org/2026.acl-long.102/)] | — |
| 2026 | ECCV | **Ceptor: Vision-Language Model-Infused Diverse Guidance for Detecting Anything** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5558)] | — |
| 2026 | ICML | **Circle-RoPE: Cone-like Decoupled Rotary Positional Embedding for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wang26bo.html)] | — |
| 2026 | ICLR | **CitySeeker: How Do VLMs Explore Embodied Urban Navigation with Implicit Human Needs?** | [[paper](https://iclr.cc/virtual/2026/poster/10008005)] | — |
| 2026 | CVPR | **Collaborative Multi-Mode Pruning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Collaborative_Multi-Mode_Pruning_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Compositional SVG Generation via VLM-Driven Hierarchical Semantic Parsing** | [[paper](https://aclanthology.org/2026.emnlp-main.2375/)] | — |
| 2026 | ECCV | **Concept-as-Tree: A Controllable Synthetic Data Framework Makes Stronger Personalized VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4499)] | — |
| 2026 | NeurIPS | **Concepts Worth Having: Refining VLM-Guided Concept Bottleneck Models with Minimal Annotations** | [[paper](https://neurips.cc/virtual/2026/poster/151925)] | — |
| 2026 | ICLR | **Constructive Distortion: Improving MLLMs with Attention-Guided Image Warping** | [[paper](https://iclr.cc/virtual/2026/poster/10009409)] | — |
| 2026 | ICML | **Contextualized Visual Personalization in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/oh26c.html)] | — |
| 2026 | ACL | **Correct When Paired, Wrong When Split: Decoupling and Editing Modality-Specific Neurons in MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.456/)] | — |
| 2026 | ACL | **CrochetBench: Can Vision-Language Models Move from Describing to Doing in Crochet Domain?** | [[paper](https://aclanthology.org/2026.acl-long.604/)] | — |
| 2026 | ACL | **CrossGuard: Safeguarding MLLMs against Joint-Modal Implicit Malicious Attacks** | [[paper](https://aclanthology.org/2026.acl-long.1178/)] | — |
| 2026 | NeurIPS | **CURE: Visual Reprogramming of Vision-Language Models under Limited Supervision** | [[paper](https://neurips.cc/virtual/2026/poster/155870)] | — |
| 2026 | ICML | **CVSearch: Empowering Multimodal LLMs with Cognitive Visual Search for High-Resolution Image Perception** | [[paper](https://proceedings.mlr.press/v306/li26bw.html)] | — |
| 2026 | NeurIPS | **DataComp-VLM: Improved open datasets for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/138991)] [[code](https://github.com/mlfoundations/dcvlm)] | — |
| 2026 | ICLR | **DaVinci: Reinforcing Visual-Structural Syntax in MLLMs for Generalized Scientific Diagram Parsing** | [[paper](https://iclr.cc/virtual/2026/poster/10009808)] | — |
| 2026 | ICML | **Debate with Images: Detecting Deceptive Behaviors in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/fang26f.html)] | — |
| 2026 | ECCV | **Decompose, Compare, and Decide: Multimodal LLMs are Implicit Few-Shot Learners** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5414)] | — |
| 2026 | NeurIPS | **Decoupled Mode Connectivity for Base-to-Novel Generalization in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/150180)] | — |
| 2026 | ICML | **Deep Residual Injection for Full-Spectrum Forensic Signal Perception in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/lin26an.html)] | — |
| 2026 | ICML | **DEGAP: Dynamic Entropy-Guided Attention Perturbation for Contrastive Decoding in Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/seo26b.html)] | — |
| 2026 | ECCV | **Delineating Knowledge Boundaries for Honest Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5732)] | — |
| 2026 | ICML | **DenseMLLM: Standard Multimodal LLMs for Dense Prediction** | [[paper](https://proceedings.mlr.press/v306/li26fg.html)] | — |
| 2026 | ICML | **Density-Aware Translation of Spurious Correlations in Zero-Shot VLMs** | [[paper](https://proceedings.mlr.press/v306/hasanebrahimi26a.html)] | — |
| 2026 | ICLR | **Detecting Misbehaviors of Large Vision-Language Models by Evidential Uncertainty Quantification** | [[paper](https://iclr.cc/virtual/2026/poster/10006649)] | — |
| 2026 | ECCV | **DEX-AR: A Dynamic Explainability Method for Autoregressive Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5425)] | — |
| 2026 | CVPR | **Dictionary-Aligned Concept Control for Safeguarding Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Luo_Dictionary-Aligned_Concept_Control_for_Safeguarding_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **DiffusionVL: Translating Any Autoregressive Models into Diffusion Vision Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4441)] | — |
| 2026 | EMNLP | **Do MLLMs Really See It: Reinforcing Visual Attention in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.434/)] | — |
| 2026 | ECCV | **Do Multimodal LLMs Understand Intraoral Dental Data? Dataset, Platform, and Baselines** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4678)] | — |
| 2026 | ECCV | **Do Vision Language Models Recognize Visual Ambiguity?** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5100)] | — |
| 2026 | EMNLP | **Do Vision Language Models Understand Human Engagement in Games?** | [[paper](https://aclanthology.org/2026.emnlp-main.1636/)] | — |
| 2026 | ICLR | **Do Vision-Language Models Respect Contextual Integrity in Location Disclosure?** | [[paper](https://iclr.cc/virtual/2026/poster/10011402)] | — |
| 2026 | ACL | **Do VLMs Have a Moral Backbone? A Study on the Fragile Morality of Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.2079/)] | — |
| 2026 | ACL | **DOSE: Data Selection for Multi-Modal LLMs via Off-the-Shelf Models** | [[paper](https://aclanthology.org/2026.findings-acl.45/)] | — |
| 2026 | ACL | **Draft, Verify, Restore: Self-Refining Historical Inscription Restoration with a Unified MLLM** | [[paper](https://aclanthology.org/2026.acl-long.1254/)] | — |
| 2026 | ICLR | **DTP: Delta-Guided Two Stage Pruning for Mamba-based Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006860)] | — |
| 2026 | ACL | **Dunhuang-Bench: How Well Do MLLMs Understand Cultural Heritage?** | [[paper](https://aclanthology.org/2026.findings-acl.888/)] | — |
| 2026 | CVPR | **DynamicGTR: Leveraging Graph Topology Representation Preferences to Boost VLM Capabilities on Graph QAs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wei_DynamicGTR_Leveraging_Graph_Topology_Representation_Preferences_to_Boost_VLM_Capabilities_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Dynamics-Aware Preference Optimization for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Dynamics-Aware_Preference_Optimization_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **ECG-R1: Protocol-Guided and Modality-Agnostic MLLM for Reliable ECG Interpretation** | [[paper](https://proceedings.mlr.press/v306/jin26l.html)] | — |
| 2026 | ACL | **EchoVLM: Dynamic Mixture-of-Experts Vision-Language Model for Universal Ultrasound Intelligence** | [[paper](https://aclanthology.org/2026.acl-long.494/)] | — |
| 2026 | CVPR | **Ego: Embedding-Guided Personalization of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Seifi_Ego_Embedding-Guided_Personalization_of_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Empowering Reliable Visual-Centric Instruction Following in MLLMs** | [[paper](https://aclanthology.org/2026.findings-acl.461/)] | — |
| 2026 | ICLR | **Endowing GPT-4 with a Humanoid Body: Building the Bridge Between Off-the-Shelf VLMs and the Physical World** | [[paper](https://iclr.cc/virtual/2026/poster/10008705)] | — |
| 2026 | NeurIPS | **ES-Merging: Biological MLLM Merging via Embedding Space Signals** | [[paper](https://neurips.cc/virtual/2026/poster/151206)] | — |
| 2026 | NeurIPS | **Event-Centric Perception in Weak-Signal Physical Streams with Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153700)] | — |
| 2026 | ECCV | **Explicit Logic Channel for Validation and Enhancement of MLLMs on Zero-Shot Tasks** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5715)] | — |
| 2026 | NeurIPS | **Fairness Failure Modes of Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/149831)] | — |
| 2026 | EMNLP | **FLUID-V: Elastic-Horizon Diffusion Decoding for Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.347/)] | — |
| 2026 | ICML | **Focusing Where Vision Matters: Selective Training for Large Vision Language Models via Visual Information Gain** | [[paper](https://proceedings.mlr.press/v306/lee26m.html)] | — |
| 2026 | ECCV | **FontCopilot: Towards Generalist Multimodal Large Language Models for Holistic Chinese Font Engineering** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3769)] | — |
| 2026 | NeurIPS | **Forced Deferral: Manipulating Routing Decisions in Multimodal LLM Cascades** | [[paper](https://neurips.cc/virtual/2026/poster/150914)] | — |
| 2026 | ICML | **FreeRet: MLLMs as Training-Free Retrievers** | [[paper](https://proceedings.mlr.press/v306/zhu26ba.html)] | — |
| 2026 | NeurIPS | **From Representational Complementarity to Dual Systems: Synergizing VLM and Vision-Only Backbones for End-to-End Driving** | [[paper](https://neurips.cc/virtual/2026/poster/148253)] | — |
| 2026 | NeurIPS | **From Senses to Decisions: The Information Flow of Auditory and Visual Perception in Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153955)] [[code](https://github.com/peterwisu/senses2decision)] | — |
| 2026 | ICML | **FUSE: Quantifying Uncertainty in Vision-Language Models by Bayesian Fusing Epistemic and Aleatoric Uncertainty** | [[paper](https://proceedings.mlr.press/v306/zhang26j.html)] | — |
| 2026 | ICML | **GAE: Unleashing Physical Potential of VLM with Generalizable Action Expert** | [[paper](https://proceedings.mlr.press/v306/liu26bf.html)] | — |
| 2026 | ACL | **Generative Giants, Retrieval Weaklings: Why do Multimodal Large Language Models Fail at Multimodal Retrieval?** | [[paper](https://aclanthology.org/2026.findings-acl.781/)] | — |
| 2026 | ECCV | **Global-Local Dual Perception for MLLMs in High-Resolution Text-Rich Image Translation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5236)] | — |
| 2026 | ICLR | **GranViT: A Fine-Grained Vision Model For Autoregressive Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008413)] | — |
| 2026 | EMNLP | **GSM8K-V: Can Vision-Language Models Solve Grade School Math Word Problems in Visual Contexts?** | [[paper](https://aclanthology.org/2026.emnlp-main.1861/)] | — |
| 2026 | NeurIPS | **Heads That Write, Not Just Point: Image Retrieval Heads in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/148545)] | — |
| 2026 | NeurIPS | **Heterogeneous Parallelism for Multimodal Large Language Model Training** | [[paper](https://neurips.cc/virtual/2026/poster/154158)] | — |
| 2026 | ECCV | **HomeGuard: VLM-based Embodied Safeguard for Identifying Contextual Risk in Household Task** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5762)] | — |
| 2026 | ACL | **How Do LLMs and VLMs Understand Viewpoint Rotation Without Vision? An Interpretability Study** | [[paper](https://aclanthology.org/2026.acl-long.496/)] | — |
| 2026 | EMNLP | **How Well Do Vision-Language Models Understand Movies?** | [[paper](https://aclanthology.org/2026.emnlp-main.1702/)] | — |
| 2026 | ICML | **Immuno-VLM: Immunizing Large Vision-Language Models via Generative Semantic Antibodies for Open-World Trustworthiness** | [[paper](https://proceedings.mlr.press/v306/fang26b.html)] | — |
| 2026 | NeurIPS | **In-Context Learning Can Help Vision Language Models Overcome Training Prior** | [[paper](https://neurips.cc/virtual/2026/poster/148820)] | — |
| 2026 | ICLR | **Inducing Dyslexia in Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011041)] | — |
| 2026 | ICLR | **InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008856)] | — |
| 2026 | EMNLP | **IntroConformal: Conformal Factuality Guarantees for Large Vision-Language Models via Introspective Signals** | [[paper](https://aclanthology.org/2026.emnlp-main.2585/)] | — |
| 2026 | ACL | **Iterative Self-Correction for Text-Driven Person Re-Identification with Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.312/)] | — |
| 2026 | ACL | **JW-SVD: Bridging the Cross-Modal Mismatch in Post-Training MLLM Compression** | [[paper](https://aclanthology.org/2026.acl-long.1977/)] | — |
| 2026 | ECCV | **KATANA: Knowledge-Aligned Topology-Aware Neural Agents for RL-Driven Vision-Language Model Compression** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5897)] | — |
| 2026 | EMNLP | **Knowing What Not to Answer: Selective Non-Compliance in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1328/)] | — |
| 2026 | CVPR | **Language-guided Frequency Modulation for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ouyang_Language-guided_Frequency_Modulation_for_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Large Vision-Language Models Get Lost in Attention** | [[paper](https://proceedings.mlr.press/v306/xi26e.html)] | — |
| 2026 | NeurIPS | **LatentRouter: Can We Choose the Right Multimodal Large Language Model Before Seeing Its Answer?** | [[paper](https://neurips.cc/virtual/2026/poster/148232)] [[code](https://github.com/LabRAI/LatentRouter)] | — |
| 2026 | ECCV | **Learning to Deny: Action Denial in Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3915)] | — |
| 2026 | NeurIPS | **Learning to Group and Order: Cross-Instance Self-Supervised RL for Vision-Centric MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153627)] | — |
| 2026 | NeurIPS | **LEGO: Sizing Rules for Budget-Aware Dense-to-MoE Conversion of Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/152122)] | — |
| 2026 | ICLR | **LingoLoop Attack: Trapping MLLMs via Linguistic Context and State Entrapment into Endless Loops** | [[paper](https://iclr.cc/virtual/2026/poster/10007735)] | — |
| 2026 | EMNLP | **Linguistic Context Recodes Visual Representations in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1819/)] | — |
| 2026 | CVPR | **Linking Perception, Confidence and Accuracy in MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Du_Linking_Perception_Confidence_and_Accuracy_in_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **LiveFigure: Generating Editable Scientific Illustration with VLM Agents** | [[paper](https://proceedings.mlr.press/v306/shao26f.html)] | — |
| 2026 | CVPR | **LLaVAShield: Safeguarding Multimodal Multi-Turn Dialogues in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_LLaVAShield_Safeguarding_Multimodal_Multi-Turn_Dialogues_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Logit-Conditioned Diffusion Decoding for Frozen Discrete-Token VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153860)] | — |
| 2026 | ACL | **Long Story Short: Disentangling Compositionality and Long-Caption Understanding in Contrastive VLMs** | [[paper](https://aclanthology.org/2026.findings-acl.2131/)] | — |
| 2026 | ACL | **MathFlow: Enhancing the Perceptual Flow of MLLMs for Visual Mathematical Problems** | [[paper](https://aclanthology.org/2026.acl-long.43/)] | — |
| 2026 | EMNLP | **MemeLens: Multilingual Multitask VLMs for Memes** | [[paper](https://aclanthology.org/2026.emnlp-main.2290/)] | — |
| 2026 | NeurIPS | **Meow-Omni 1: A Multimodal Large Language Model for Feline Ethology** | [[paper](https://neurips.cc/virtual/2026/poster/151616)] [[code](https://github.com/smgjch/Meow-Omni-1)] | — |
| 2026 | NeurIPS | **MicroWorld: Empowering Multimodal Large Language Models to Bridge the Microscopic Domain Gap with Multimodal Attributed Property Graph** | [[paper](https://neurips.cc/virtual/2026/poster/151480)] | — |
| 2026 | NeurIPS | **Mimicking the Physicist's Eye: A VLM-centric Approach for Physics Formula Discovery** | [[paper](https://neurips.cc/virtual/2026/poster/155268)] | — |
| 2026 | ICML | **Mind-Omni: A Unified Multi-Task Framework for Brain-Vision-Language Modeling via Discrete Diffusion** | [[paper](https://proceedings.mlr.press/v306/lu26d.html)] | — |
| 2026 | NeurIPS | **Mirror, Mirror on the Wall: Can VLM Agents Tell Who They Are at All?** | [[paper](https://neurips.cc/virtual/2026/poster/139456)] [[code](https://github.com/tommyz94/mirror-mirror-on-the-wall)] | — |
| 2026 | ACL | **MirrorCAPTCHA: Wild CAPTCHA, Wild Distribution, Wild Web-based Platform Meet Multimodal LLM Agents** | [[paper](https://aclanthology.org/2026.acl-long.1431/)] | — |
| 2026 | ICML | **Mitigating Mask Prior Drift and Positional Attention Collapse in Large Diffusion Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/hong26k.html)] | — |
| 2026 | ICLR | **Mixing Importance with Diversity: Joint Optimization for KV Cache Compression in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010980)] | — |
| 2026 | CVPR | **MLLM-HWSI: A Multimodal Large Language Model for Hierarchical Whole Slide Image Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Alawode_MLLM-HWSI_A_Multimodal_Large_Language_Model_for_Hierarchical_Whole_Slide_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **MLLMs Fail to Refuse when Using Tools Agentically** | [[paper](https://neurips.cc/virtual/2026/poster/139387)] | — |
| 2026 | ACL | **MM-ShiftKV: Decode-Aware Prefill-Stage KV Selection for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1447/)] | — |
| 2026 | ACL | **Mobile-R1: Towards Interactive Capability for VLM-Based Mobile Agent via Systematic Training** | [[paper](https://aclanthology.org/2026.acl-long.1422/)] | — |
| 2026 | NeurIPS | **Modality-Aware Expert Pruning for MoE-Based Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/148334)] | — |
| 2026 | ICLR | **Mordal: Automated Pretrained Model Selection for Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008808)] | — |
| 2026 | ACL | **More Images, More Problems? A Controlled Analysis of VLM Failure Modes.** | [[paper](https://aclanthology.org/2026.findings-acl.366/)] | — |
| 2026 | ACL | **More Than Meets the Eye: Measuring the Semiotic Gap in Vision-Language Models via Semantic Anchorage** | [[paper](https://aclanthology.org/2026.acl-long.717/)] | — |
| 2026 | ACL | **MPTc-Bench: Measuring Cross-market Generative Ability of Vision-Language Models via Movie Poster Transcreation** | [[paper](https://aclanthology.org/2026.findings-acl.1889/)] | — |
| 2026 | NeurIPS | **MSP: Modality Self-Play for Training Multimodal LLMs Without Paired Cross-Modal Data** | [[paper](https://neurips.cc/virtual/2026/poster/150756)] | — |
| 2026 | ACL | **MT3: A Synergistic Multi-Task RL Framework for Specializing MLLMs in Text Image Machine Translation** | [[paper](https://aclanthology.org/2026.acl-long.460/)] | — |
| 2026 | ICML | **MulFCoder: Framework-conditioned Multi-agent for MLLM-based Multi-framework Front-end Code Generation** | [[paper](https://proceedings.mlr.press/v306/wu26an.html)] | — |
| 2026 | ACL | **Multimodal Large Language Models for Multi-Subject In-Context Image Generation** | [[paper](https://aclanthology.org/2026.acl-long.1518/)] | — |
| 2026 | ICLR | **Multimodal LLM-assisted Evolutionary Search for Programmatic Control Policies** | [[paper](https://iclr.cc/virtual/2026/poster/10009799)] | — |
| 2026 | ACL | **Multiplication in Multimodal LLMs: Computation with Text, Image, and Audio Inputs** | [[paper](https://aclanthology.org/2026.findings-acl.2025/)] | — |
| 2026 | CVPR | **mVLM: A Vision Language Model for mNPUs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_mVLM_A_Vision_Language_Model_for_mNPUs_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Naming to Learn: Class Incremental Learning for Vision-Language Model with Unlabeled Data** | [[paper](https://iclr.cc/virtual/2026/poster/10010376)] | — |
| 2026 | CVPR | **Nonparametric Deep Fine-grained Clustering with Low-Rank Guided Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ye_Nonparametric_Deep_Fine-grained_Clustering_with_Low-Rank_Guided_Vision-Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **ODI-Bench: Can MLLMs Understand Immersive Omnidirectional Environments?** | [[paper](https://iclr.cc/virtual/2026/poster/10008235)] | — |
| 2026 | EMNLP | **OmniDenoise: Diffusion MultiModal LLMs for Omni-Modal Understanding and Prediction** | [[paper](https://aclanthology.org/2026.emnlp-main.924/)] | — |
| 2026 | EMNLP | **One Model, Many Graphs: Learning over Attributed Graphs across Heterogeneous Modalities with Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1145/)] | — |
| 2026 | NeurIPS | **OpenView: Empowering MLLMs with Out-of-view VQA** | [[paper](https://neurips.cc/virtual/2026/poster/139567)] | — |
| 2026 | ICLR | **OptMerge: Unifying Multimodal LLM Capabilities and Modalities via Model Merging** | [[paper](https://iclr.cc/virtual/2026/poster/10009934)] | — |
| 2026 | CVPR | **OralGPT-Omni: A Versatile Dental Multimodal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hao_OralGPT-Omni_A_Versatile_Dental_Multimodal_Large_Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Patch-as-Decodable-Token: Towards Unified Multi-Modal Vision Tasks in MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10006656)] | — |
| 2026 | NeurIPS | **Pathways of Visual Information Flow in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153514)] [[code](https://github.com/israfelsr/vlm-pathways)] | — |
| 2026 | NeurIPS | **PCFBench: How Far Can Large Vision-Language Models Go in Physics-aware Photonic Inverse Design?** | [[paper](https://neurips.cc/virtual/2026/poster/139614)] | — |
| 2026 | ECCV | **Personalizing MLLMs via Reinforced Multimodal Reference Game** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5181)] | — |
| 2026 | CVPR | **PersonaVLM: Long-Term Personalized Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Nie_PersonaVLM_Long-Term_Personalized_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Phase-wise MLLM Tuning for Multi-framework WebUI Code Generation** | [[paper](https://neurips.cc/virtual/2026/poster/148777)] | — |
| 2026 | NeurIPS | **PolyVision: Conditional Visual Scaling Via Dynamic Expert Routing For Vision-Centric MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/151361)] | — |
| 2026 | ICML | **Position: Deciphering the Functions of DNAs, RNAs, and Proteins Should Consider Multi-Modal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/xie26af.html)] | — |
| 2026 | NeurIPS | **Position: Telic Errors Make VLMs Unreliable Annotators in Sensitive Contexts** | [[paper](https://neurips.cc/virtual/2026/poster/140068)] | — |
| 2026 | ICML | **Position: What Cézanne Knew About Visual Intelligence That Vision-Language Models Miss** | [[paper](https://proceedings.mlr.press/v306/hasan26a.html)] | — |
| 2026 | ICLR | **Post-hoc Probabilistic Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008979)] | — |
| 2026 | NeurIPS | **POST: Progressive Object-Slot Tokenization for Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153877)] | — |
| 2026 | CVPR | **Predictive Regularization Against Visual Representation Degradation in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Predictive_Regularization_Against_Visual_Representation_Degradation_in_Multimodal_Large_Language_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Protecting multimodal large language models against misleading visualizations** | [[paper](https://aclanthology.org/2026.acl-long.377/)] | — |
| 2026 | ECCV | **Prune Once: Retraining-Free Task-Agnostic Pruning for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5854)] | — |
| 2026 | CVPR | **PureProof: Diffusion-Resistant Black-box Targeted Attack on Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cao_PureProof_Diffusion-Resistant_Black-box_Targeted_Attack_on_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Q-ViK: Question-Guided Visual KV Cache Eviction for Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/148422)] [[code](https://github.com/ssoree912/Q-ViK)] | — |
| 2026 | ICLR | **QLIP: A Dynamic Quadtree Vision Prior Enhances MLLM Performance Without Retraining** | [[paper](https://iclr.cc/virtual/2026/poster/10010782)] | — |
| 2026 | ICML | **R1-SyntheticVL: Is Synthetic Data from Generative Models Ready for Multimodal Large Language Model?** | [[paper](https://proceedings.mlr.press/v306/zhang26dj.html)] | — |
| 2026 | ICLR | **RAR: Reversing Visual Attention Re-Sinking for Unlocking Potential in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006641)] | — |
| 2026 | ECCV | **RAU: Reference-based Anatomical Understanding with Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3449)] | — |
| 2026 | CVPR | **RE-VLM: Event-Augmented Vision-Language Model for Scene Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_RE-VLM_Event-Augmented_Vision-Language_Model_for_Scene_Understanding_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Reading Images Like Texts: Sequential Image Understanding in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007231)] | — |
| 2026 | ACL | **Reducing Peak Memory Usage for Modern Multimodal Large Language Model Pipelines** | [[paper](https://aclanthology.org/2026.findings-acl.1422/)] | — |
| 2026 | ACL | **ReGATE: Learning Faster and Better with Fewer Tokens in MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.2154/)] | — |
| 2026 | NeurIPS | **Render Structure Uncertainty for HTML Repair in  MLLM-based UI-to-Code Generation** | [[paper](https://neurips.cc/virtual/2026/poster/154842)] | — |
| 2026 | NeurIPS | **ReToken: Improving Long-Context VLMs with Visual Retrieval Token** | [[paper](https://neurips.cc/virtual/2026/poster/155661)] [[code](https://github.com/avaxiao/ReToken)] | — |
| 2026 | NeurIPS | **Retrieval Heads Meet Vision: Uncovering How VLMs Locate and Extract Visual Information** | [[paper](https://neurips.cc/virtual/2026/poster/155146)] | — |
| 2026 | NeurIPS | **Revealing Epistemic Uncertainty in MLLMs via Causal-Invariant Masking** | [[paper](https://neurips.cc/virtual/2026/poster/155863)] [[code](https://github.com/E-Galois/Causal-Invariant-Masking)] | — |
| 2026 | NeurIPS | **Revealing the Gap in Human and VLM Scene Description through Counterfactual Semantic Saliency** | [[paper](https://neurips.cc/virtual/2026/poster/154819)] | — |
| 2026 | EMNLP | **ReViCo: Unveiling the Limitations of VLMs in Visual Text Understanding via Error Correction** | [[paper](https://aclanthology.org/2026.emnlp-main.845/)] | — |
| 2026 | ICLR | **RL makes MLLMs see better than SFT** | [[paper](https://iclr.cc/virtual/2026/poster/10011622)] | — |
| 2026 | ICML | **RoboOmni: Actions Are Just Another Modality for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wang26v.html)] | — |
| 2026 | ACL | **ROSCO-Omni: Multimodal LLM-Based Communication Understanding for Non- and Minimally-Speaking Autistic Individuals** | [[paper](https://aclanthology.org/2026.findings-acl.2011/)] | — |
| 2026 | NeurIPS | **ROSE: Risk-Aware Orthogonal Subspace Navigation for Lifelong Knowledge Editing in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155206)] [[code](https://github.com/sunlitsong/ROSE)] | — |
| 2026 | CVPR | **Rosetta Stone For Unified MLLMs: A Unified Tokenizer to Decipher Understanding and Generation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Rosetta_Stone_For_Unified_MLLMs_A_Unified_Tokenizer_to_Decipher_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **SaFeR-Steer: Evolving Multi-Turn MLLMs via Synthetic Bootstrapping and Feedback Dynamics** | [[paper](https://aclanthology.org/2026.emnlp-main.1295/)] | — |
| 2026 | ACL | **SafeSteer: A Decoding-level Defense Mechanism for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.916/)] | — |
| 2026 | EMNLP | **Same Answer, Different Representations: Hidden instability in VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1803/)] | — |
| 2026 | CVPR | **Same Content, Different Answers: Cross-Modal Inconsistency in MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/van_Sprang_Same_Content_Different_Answers_Cross-Modal_Inconsistency_in_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Same or Not? Enhancing Visual Perception in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Marsili_Same_or_Not_Enhancing_Visual_Perception_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Same Pool, Different Answer: Stable Best-of-N Selection for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5077)] | — |
| 2026 | NeurIPS | **See it to Place it: Evolving Macro Placements with Vision Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153841)] | — |
| 2026 | ACL | **See or Say Graphs: Agent-Driven Scalable Graph Understanding with Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.2066/)] | — |
| 2026 | ICML | **Seeing is Understanding: Unlocking Causal Attention into Modality-Mutual Attention for Multimodal LLMs** | [[paper](https://proceedings.mlr.press/v306/wang26ij.html)] | — |
| 2026 | ICLR | **Seeing Through Deception: Uncovering Misleading Creator Intent in Multimodal News with Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011977)] | — |
| 2026 | EMNLP | **Self-Evolving Vision Language Models for Structured Visual Understanding** | [[paper](https://aclanthology.org/2026.emnlp-main.1685/)] | — |
| 2026 | NeurIPS | **Semantic Consistency of Vision Tokens: A Vision-Centric Perspective on Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/154149)] | — |
| 2026 | EMNLP | **Semantic Head Specialization Guides Hybrid ViT Attention for Multimodal LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.981/)] | — |
| 2026 | ICML | **Semantic Impact–Driven Visual Scheduling for Vision Language Models** | [[paper](https://proceedings.mlr.press/v306/wang26ej.html)] | — |
| 2026 | CVPR | **SIF: Semantically In-Distribution Fingerprints for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_SIF_Semantically_In-Distribution_Fingerprints_for_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **SketchVLM: Vision language models can annotate images to explain thoughts and guide users** | [[paper](https://aclanthology.org/2026.emnlp-main.2449/)] | — |
| 2026 | ICML | **SLQ: Bridging Modalities via Shared Latent Queries for Retrieval with Frozen MLLMs** | [[paper](https://proceedings.mlr.press/v306/lou26e.html)] | — |
| 2026 | CVPR | **Soft Modality-Guided Expert Specialization in MoE-VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bo_Soft_Modality-Guided_Expert_Specialization_in_MoE-VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Sparsity Forcing: Reinforcing Token Sparsity of MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008099)] | — |
| 2026 | ICML | **Spectral Heat Flow for Conservative Token Condensation in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/li26ce.html)] | — |
| 2026 | NeurIPS | **Spectral Stratification of Semantic Abstraction in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/154946)] | — |
| 2026 | ICML | **Speech-Audio Compositional Attacks on Multimodal LLMs and Their Defense with SALMONN-Guard** | [[paper](https://proceedings.mlr.press/v306/yang26dg.html)] | — |
| 2026 | NeurIPS | **Squeezing Capacity from Multimodal Large Language Models for Subject-driven Generation** | [[paper](https://neurips.cc/virtual/2026/poster/155906)] | — |
| 2026 | EMNLP | **Stabilizing Unsupervised Self-Evolution of MLLMs via Continuous Softened Retracing reSampling** | [[paper](https://aclanthology.org/2026.emnlp-main.199/)] | — |
| 2026 | ECCV | **Starve to Perceive: Taming Lazy Perception in VLMs with Constrained Visual Bandwidth** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4069)] | — |
| 2026 | ACL | **STELLA: A Multimodal LLM for Protein Functional Annotation via Unified Sequence-Structure Encoding** | [[paper](https://aclanthology.org/2026.findings-acl.1254/)] | — |
| 2026 | CVPR | **StructXLIP: Enhancing Vision-language Models with Multimodal Structural Cues** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ruan_StructXLIP_Enhancing_Vision-language_Models_with_Multimodal_Structural_Cues_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **System-Mediated Attention Imbalances Make Vision-Language Models Say Yes** | [[paper](https://aclanthology.org/2026.findings-acl.1940/)] | — |
| 2026 | NeurIPS | **TAMEing the Open-World Personalization: Towards Open-Set Personalized MLLM Assistant** | [[paper](https://neurips.cc/virtual/2026/poster/150003)] [[code](https://github.com/ronpay/TAME-O)] | — |
| 2026 | ECCV | **Text-Guided 6D Object Pose Rearrangement via Closed-Loop VLM Agents** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3785)] | — |
| 2026 | ACL | **Textual Steering Vectors Can Improve Visual Understanding in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1861/)] | — |
| 2026 | CVPR | **The Coherence Trap: When MLLM-Crafted Narratives Exploit Manipulated Visual Contexts** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_The_Coherence_Trap_When_MLLM-Crafted_Narratives_Exploit_Manipulated_Visual_Contexts_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **The Geometry of Representational Failures in Vision Language Models** | [[paper](https://proceedings.mlr.press/v306/savietto26a.html)] | — |
| 2026 | EMNLP | **The Illusion of Expertise: Narrow Finetuning Induces Persistent Domain Priors in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1668/)] | — |
| 2026 | EMNLP | **Tinted Frames: Question Framing Blinds Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1746/)] | — |
| 2026 | ACL | **Tiny Scales, Great Challenges: The Limits of Multimodal LLMs in Scale Recognition** | [[paper](https://aclanthology.org/2026.acl-long.1887/)] | — |
| 2026 | ICLR | **To Sink or Not to Sink: Visual Information Pathways in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007059)] | — |
| 2026 | CVPR | **Token Warping Helps MLLMs Look from Nearby Viewpoints** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Token_Warping_Helps_MLLMs_Look_from_Nearby_Viewpoints_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Tokenization Allows Multimodal Large Language Models to Understand, Generate and Edit Architectural Floor Plans** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Qin_Tokenization_Allows_Multimodal_Large_Language_Models_to_Understand_Generate_and_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Toward Cognitive Supersensing in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149050)] | — |
| 2026 | ACL | **Towards Unified Multimodal Large Language Models: A survey** | [[paper](https://aclanthology.org/2026.findings-acl.1853/)] | — |
| 2026 | NeurIPS | **Training Long-Context Vision-Language Models Effectively with Generalization Beyond 128K Context** | [[paper](https://neurips.cc/virtual/2026/poster/148393)] | — |
| 2026 | ICML | **Training-Free Multimodal Large Language Model Orchestration** | [[paper](https://proceedings.mlr.press/v306/xie26t.html)] | — |
| 2026 | ECCV | **Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3809)] | — |
| 2026 | CVPR | **TreeTeaming: Autonomous Red-Teaming of Vision-Language Models via Hierarchical Strategy Exploration** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_TreeTeaming_Autonomous_Red-Teaming_of_Vision-Language_Models_via_Hierarchical_Strategy_Exploration_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Turning Internal Gap into Self-Improvement: Promoting the Generation-Understanding Unification in MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10006974)] | — |
| 2026 | ICLR | **U-MARVEL: Unveiling Key Factors for Universal Multimodal Retrieval via Embedding Learning with MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010850)] | — |
| 2026 | NeurIPS | **UMPIRE: Uncertainty Quantification for Multimodal Large Language Models with Incoherence-adjusted Semantic Volume** | [[paper](https://neurips.cc/virtual/2026/poster/152113)] | — |
| 2026 | CVPR | **Uncertainty-Aware Exploratory Direct Preference Optimization for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Uncertainty-Aware_Exploratory_Direct_Preference_Optimization_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Understanding and Mitigating Token-Pruning-Induced Vulnerabilities in VLMs** | [[paper](https://proceedings.mlr.press/v306/wang26fm.html)] | — |
| 2026 | CVPR | **Understanding Counting Mechanisms in Large Language and Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hasani_Understanding_Counting_Mechanisms_in_Large_Language_and_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **UniEdit-I: Training-free Image Editing for Unified VLM via Iterative Understanding, Editing and Verifying** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bai_UniEdit-I_Training-free_Image_Editing_for_Unified_VLM_via_Iterative_Understanding_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Unified Generation and Self-Verification for Vision-Language Models via Advantage Decoupled Preference Optimization** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Qiu_Unified_Generation_and_Self-Verification_for_Vision-Language_Models_via_Advantage_Decoupled_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **UniHM: Unified Dexterous Hand Manipulation with Vision Language Model** | [[paper](https://iclr.cc/virtual/2026/poster/10008497)] | — |
| 2026 | ICML | **Universal Skeleton Understanding via Differentiable Rendering and MLLMs** | [[paper](https://proceedings.mlr.press/v306/wang26dv.html)] | — |
| 2026 | CVPR | **Unleashing the Intrinsic Visual Representation Capability of Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Unleashing_the_Intrinsic_Visual_Representation_Capability_of_Multimodal_Large_Language_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Unveiling the Visual Counting Bottleneck in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/pang26c.html)] | — |
| 2026 | NeurIPS | **V-LUMEN: Visual Lookup Memory for Embedding Scaling in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/154969)] [[code](https://github.com/miso-choi/V-Lumen)] | — |
| 2026 | CVPR | **Variation-aware Vision Token Dropping for Faster Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Variation-aware_Vision_Token_Dropping_for_Faster_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **VersaViT: Enhancing MLLM Vision Backbones via Task-Guided Optimization** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3750)] | — |
| 2026 | NeurIPS | **VFIG: Vectorizing Complex Figures in SVG with Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/138880)] | — |
| 2026 | ICLR | **ViPER: Empowering the Self-Evolution of Visual Perception Abilities in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006853)] | — |
| 2026 | EMNLP | **VisEditBench: Can Vision-Language Models Edit Visualization Code from Multimodal Feedback?** | [[paper](https://aclanthology.org/2026.emnlp-main.1038/)] | — |
| 2026 | ICML | **Vision-DeepResearch: Incentivizing DeepResearch Capability in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/huang26bx.html)] | — |
| 2026 | ACL | **Vision-Language Models Mistake Head Orientation for Gaze Direction: Nonverbal Conversation Cues** | [[paper](https://aclanthology.org/2026.findings-acl.504/)] | — |
| 2026 | NeurIPS | **Vision-Language Models Should Commit to a Cézannian Specification** | [[paper](https://neurips.cc/virtual/2026/poster/140095)] | — |
| 2026 | EMNLP | **Vision-Language Models Suppress Female Representations Under Ambiguous Input** | [[paper](https://aclanthology.org/2026.emnlp-main.1747/)] | — |
| 2026 | ICLR | **Vision-Zero: Scalable VLM Self-Evolution via Multi-Agent Self-Play** | [[paper](https://iclr.cc/virtual/2026/poster/10007098)] | — |
| 2026 | CVPR | **VisMem: Latent Vision Memory Unlocks Potential of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yu_VisMem_Latent_Vision_Memory_Unlocks_Potential_of_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **VISOR++ : VISUAL INPUT BASED STEERING FOR LARGE VISION LANGUAGE MODELS** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5990)] | — |
| 2026 | CVPR | **VisPlay: Self-Evolving Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/He_VisPlay_Self-Evolving_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Visual Expert Skipping for MoE-MLLMs via K-Armed Bandit based Expert Estimation** | [[paper](https://neurips.cc/virtual/2026/poster/151613)] [[code](https://github.com/chowhongbo/KAB-MOE)] | — |
| 2026 | ICLR | **Visual Jigsaw Post-Training Improves MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10007002)] | — |
| 2026 | ICML | **Visual Persuasion: What Influences Decisions of Vision-Language Models?** | [[paper](https://proceedings.mlr.press/v306/cherep26a.html)] | — |
| 2026 | ICLR | **Visual symbolic mechanisms: Emergent symbol processing in Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011643)] | — |
| 2026 | NeurIPS | **Visual-Redundancy-Controlled Parallel Decoding for Diffusion-Based Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/148225)] | — |
| 2026 | ICLR | **ViTSP: A Vision Language Models Guided Framework for Solving Large-Scale Traveling Salesman Problems** | [[paper](https://iclr.cc/virtual/2026/poster/10011752)] | — |
| 2026 | EMNLP | **VTCBench: Can Vision-Language Models Understand Long Contexts with Vision-Text Compression?** | [[paper](https://aclanthology.org/2026.emnlp-main.145/)] | — |
| 2026 | ICLR | **WAVE: Learning Unified & Versatile Audio-Visual Embeddings with Multimodal LLM** | [[paper](https://iclr.cc/virtual/2026/poster/10009925)] | — |
| 2026 | ICML | **WeatherSyn: An Instruction Tuning MLLM For Weather Forecasting Report Generation** | [[paper](https://proceedings.mlr.press/v306/zheng26j.html)] | — |
| 2026 | CVPR | **WeMMU: Enhanced Bridging of Vision-Language Models and Diffusion Models via Noisy Query Tokens** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_WeMMU_Enhanced_Bridging_of_Vision-Language_Models_and_Diffusion_Models_via_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **What Users Leave Unsaid: Under-Specified Queries Limit Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.528/)] | — |
| 2026 | EMNLP | **When Discourse Pressures Conflict: Information Structure in Vision-Language Model Outputs** | [[paper](https://aclanthology.org/2026.emnlp-main.1499/)] | — |
| 2026 | EMNLP | **When Irrelevant Text Matters: Affine Margin Shifts in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.884/)] | — |
| 2026 | NeurIPS | **When Language Overrules: Revealing Text Dominance in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149375)] | — |
| 2026 | ICLR | **When MLLMs Meet Compression Distortion: A Coding Paradigm Tailored to MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008908)] | — |
| 2026 | ACL | **When Seeing Overrides Knowing: Disentangling Knowledge Conflicts in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.642/)] | — |
| 2026 | ECCV | **When Sinks Help or Hurt: Unified Framework for Attention Sink in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3694)] | — |
| 2026 | CVPR | **Where MLLMs Attend and What They Rely On: Explaining Autoregressive Token Generation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Where_MLLMs_Attend_and_What_They_Rely_On_Explaining_Autoregressive_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Where to Connect? Boosting MLLMs via Dynamic Gated Pathways across ALL ViT and LLM Layers** | [[paper](https://neurips.cc/virtual/2026/poster/153232)] | — |
| 2026 | ICLR | **Why Keep Your Doubts to Yourself? Trading Visual Uncertainties among Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006437)] | — |
| 2026 | CVPR | **Widget2Code: From Visual Widgets to UI Code via Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Widget2Code_From_Visual_Widgets_to_UI_Code_via_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Would you still call this Dax? Novel Visual References in VLMs and Humans** | [[paper](https://aclanthology.org/2026.emnlp-main.700/)] | — |
| 2026 | ICML | **Zero-Shot Rankability: Revealing Latent Ordinal Structure in Multimodal Large Language Models via Language** | [[paper](https://proceedings.mlr.press/v306/hyeon-woo26a.html)] | — |
| 2026 | ACL | **“I See What You Did There”: Can Large Vision-Language Models Understand Multimodal Puns?** | [[paper](https://aclanthology.org/2026.acl-long.444/)] | — |
| 2025 | NeurIPS | **AC-LoRA: (Almost) Training-Free Access Control Aware Multi-Modal LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4e8b59ecd89b997ffbb8f2d146397f52-Abstract-Conference.html)] | — |
| 2025 | ACL | **Advancing General Multimodal Capability of Vision-language Models with Pyramid-descent Visual Position Encoding** | [[paper](https://aclanthology.org/2025.findings-acl.327/)] | — |
| 2025 | ACL | **Aligning VLM Assistants with Personalized Situated Cognition** | [[paper](https://aclanthology.org/2025.acl-long.484/)] | — |
| 2025 | ICML | **An Empirical Study on Configuring In-Context Learning Demonstrations for Unleashing MLLMs’ Sentimental Perception Capability** | [[paper](https://proceedings.mlr.press/v267/wu25ao.html)] | — |
| 2025 | ICLR | **Analyzing and Boosting the Power of Fine-Grained Visual Recognition for Multi-modal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28323)] | — |
| 2025 | ICCV | **Analyzing Finetuning Representation Shift for Multimodal LLMs Steering** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Khayatan_Analyzing_Finetuning_Representation_Shift_for_Multimodal_LLMs_Steering_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Are Large Vision Language Models Good Game Players?** | [[paper](https://iclr.cc/virtual/2025/poster/29074)] | — |
| 2025 | ACL | **Are Multimodal Large Language Models Pragmatically Competent Listeners in Simple Reference Resolution Tasks?** | [[paper](https://aclanthology.org/2025.findings-acl.1236/)] | — |
| 2025 | EMNLP | **ARXSA: A General Negative Feedback Control Theory in Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.591/)] | — |
| 2025 | NeurIPS | **Attention! Your Vision Language Model Could Be Maliciously Manipulated** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/baf0fab890edc9dce805d7c518058712-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Attribute-based Visual Reprogramming for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28650)] | — |
| 2025 | EMNLP | **Attribution and Application of Multiple Neurons in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.625/)] | — |
| 2025 | CVPR | **Augmenting Multimodal LLMs with Self-Reflective Tokens for Knowledge-based Visual Question Answering** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Cocchi_Augmenting_Multimodal_LLMs_with_Self-Reflective_Tokens_for_Knowledge-based_Visual_Question_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Auto-Controlled Image Perception in MLLMs via Visual Perception Tokens** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Auto-Controlled_Image_Perception_in_MLLMs_via_Visual_Perception_Tokens_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **AutoCLIP: Auto-tuning Zero-Shot Classifiers for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/31476)] | — |
| 2025 | EMNLP | **Automating Steering for Safe Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.41/)] | — |
| 2025 | EMNLP | **BannerAgency: Advertising Banner Design with Multimodal LLM Agents** | [[paper](https://aclanthology.org/2025.emnlp-main.214/)] | — |
| 2025 | ICML | **Be Confident: Uncovering Overfitting in MLLM Multi-Task Tuning** | [[paper](https://proceedings.mlr.press/v267/huang25r.html)] | — |
| 2025 | NeurIPS | **Bifrost-1: Bridging Multimodal LLMs and Diffusion Models with Patch-level CLIP Latents** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/651516f9bc689d5508285f0784c0d90b-Abstract-Conference.html)] | — |
| 2025 | ACL | **Blinded by Context: Unveiling the Halo Effect of MLLM in AI Hiring** | [[paper](https://aclanthology.org/2025.findings-acl.1338/)] | — |
| 2025 | CVPR | **BlueLM-V-3B: Algorithm and System Co-Design for Multimodal Large Language Models on Mobile Devices** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lu_BlueLM-V-3B_Algorithm_and_System_Co-Design_for_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Both Text and Images Leaked! A Systematic Analysis of Data Contamination in Multimodal LLM** | [[paper](https://aclanthology.org/2025.findings-emnlp.556/)] | — |
| 2025 | ICLR | **Bridging Compressed Image Latents and Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30277)] | — |
| 2025 | CVPR | **Bridging Modalities: Improving Universal Multimodal Retrieval by Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Burn After Reading: Do Multimodal Large Language Models Truly Capture Order of Events in Image Sequences?** | [[paper](https://aclanthology.org/2025.findings-acl.1248/)] | — |
| 2025 | ICCV | **CalliReader: Contextualizing Chinese Calligraphy via an Embedding-Aligned Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Luo_CalliReader_Contextualizing_Chinese_Calligraphy_via_an_Embedding-Aligned_Vision-Language_Model_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Can MLLMs Understand the Deep Implication Behind Chinese Images?** | [[paper](https://aclanthology.org/2025.acl-long.700/)] | — |
| 2025 | NeurIPS | **Can Multi-Modal LLMs Provide Live Step-by-Step Task Guidance?** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/207be3da143f1043336627c5d25aae50-Abstract-Conference.html)] | — |
| 2025 | ACL | **Can Vision Language Models Understand Mimed Actions?** | [[paper](https://aclanthology.org/2025.findings-acl.1372/)] | — |
| 2025 | EMNLP | **Can Vision-Language Models Solve Visual Math Equations?** | [[paper](https://aclanthology.org/2025.emnlp-main.547/)] | — |
| 2025 | ACL | **Can VLMs Actually See and Read? A Survey on Modality Collapse in Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.1256/)] | — |
| 2025 | EMNLP | **Can VLMs Recall Factual Associations From Visual References?** | [[paper](https://aclanthology.org/2025.findings-emnlp.850/)] | — |
| 2025 | ICCV | **CapeLLM: Support-Free Category-Agnostic Pose Estimation with Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Kim_CapeLLM_Support-Free_Category-Agnostic_Pose_Estimation_with_Multimodal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Caution for the Environment: Multimodal LLM Agents are Susceptible to Environmental Distractions** | [[paper](https://aclanthology.org/2025.acl-long.1087/)] | — |
| 2025 | ACL | **Centurio: On Drivers of Multilingual Ability of Large Vision-Language Model** | [[paper](https://aclanthology.org/2025.acl-long.143/)] | — |
| 2025 | ICLR | **CHiP: Cross-modal Hierarchical Direct Preference Optimization for Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2025/poster/30804)] | — |
| 2025 | EMNLP | **CHURRO: Making History Readable with an Open-Weight Large Vision-Language Model for High-Accuracy, Low-Cost Historical Text Recognition** | [[paper](https://aclanthology.org/2025.emnlp-main.1763/)] | — |
| 2025 | NeurIPS | **CoFFT: Chain of Foresight-Focus Thought for Visual Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/98b89a6e3e53eb97960fbd8d3bff37be-Abstract-Conference.html)] | — |
| 2025 | ICCV | **CompCap: Improving Multimodal Large Language Models with Composite Captions** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_CompCap_Improving_Multimodal_Large_Language_Models_with_Composite_Captions_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Compositional Entailment Learning for Hyperbolic Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/31060)] | — |
| 2025 | CVPR | **Conformal Prediction and MLLM aided Uncertainty Quantification in Scene Graph Generation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Nag_Conformal_Prediction_and_MLLM_aided_Uncertainty_Quantification_in_Scene_Graph_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **CORDIAL: Can Multimodal Large Language Models Effectively Understand Coherence Relationships?** | [[paper](https://aclanthology.org/2025.acl-long.1033/)] | — |
| 2025 | ICML | **Cowpox: Towards the Immunity of VLM-based Multi-Agent Systems** | [[paper](https://proceedings.mlr.press/v267/wu25aq.html)] | — |
| 2025 | CVPR | **Cropper: Vision-Language Model for Image Cropping through In-Context Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Cropper_Vision-Language_Model_for_Image_Cropping_through_In-Context_Learning_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Cross-modal Information Flow in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Cross-modal_Information_Flow_in_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Cultivating Gaming Sense for Yourself: Making VLMs Gaming Experts** | [[paper](https://aclanthology.org/2025.acl-long.643/)] | — |
| 2025 | ACL | **Design Choices for Extending the Context Length of Visual Language Models** | [[paper](https://aclanthology.org/2025.acl-long.1603/)] | — |
| 2025 | CVPR | **DiffSensei: Bridging Multi-Modal LLMs and Diffusion Models for Customized Manga Generation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_DiffSensei_Bridging_Multi-Modal_LLMs_and_Diffusion_Models_for_Customized_Manga_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Digi-Q: Learning VLM Q-Value Functions for Training Device-Control Agents** | [[paper](https://iclr.cc/virtual/2025/poster/30502)] | — |
| 2025 | EMNLP | **DivScene: Towards Open-Vocabulary Object Navigation with Large Vision Language Models in Diverse Scenes** | [[paper](https://aclanthology.org/2025.findings-emnlp.513/)] | — |
| 2025 | ACL | **Do Multimodal Large Language Models Truly See What We Point At? Investigating Indexical, Iconic, and Symbolic Gesture Comprehension** | [[paper](https://aclanthology.org/2025.acl-short.40/)] | — |
| 2025 | ICML | **Do Vision-Language Models Really Understand Visual Language?** | [[paper](https://proceedings.mlr.press/v267/hou25c.html)] | — |
| 2025 | NeurIPS | **Don't Just Chase “Highlighted Tokens” in MLLMs: Revisiting Visual Holistic Context Retention** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/38b445e98823a02479582302ee3aa8e4-Abstract-Conference.html)] | — |
| 2025 | ICML | **DS-VLM: Diffusion Supervision Vision Language Model** | [[paper](https://proceedings.mlr.press/v267/sun25p.html)] | — |
| 2025 | ICCV | **Dynamic Multimodal Prototype Learning in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhu_Dynamic_Multimodal_Prototype_Learning_in_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Eagle 2.5: Boosting Long-Context Post-Training for Frontier Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/833295cb9278a3ba973842a94ea68e3c-Abstract-Conference.html)] | — |
| 2025 | ICML | **EasyRef: Omni-Generalized Group Image Reference for Diffusion Models via Multimodal LLM** | [[paper](https://proceedings.mlr.press/v267/zong25a.html)] | — |
| 2025 | CVPR | **Embodied Scene Understanding for Vision Language Models via MetaVQA** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Embodied_Scene_Understanding_for_Vision_Language_Models_via_MetaVQA_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Enhancing Large Vision-Language Models with Ultra-Detailed Image Caption Generation** | [[paper](https://aclanthology.org/2025.emnlp-main.1357/)] | — |
| 2025 | ICCV | **Enhancing Numerical Prediction of MLLMs with Soft Labeling** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Enhancing_Numerical_Prediction_of_MLLMs_with_Soft_Labeling_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Enhancing Vision-Language Model Reliability with Uncertainty-Guided Dropout Decoding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/db48d94a42706019262ed8304fa658c5-Abstract-Conference.html)] | — |
| 2025 | CVPR | **EventGPT: Event Stream Understanding with Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_EventGPT_Event_Stream_Understanding_with_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Exposing and Addressing Cross-Task Inconsistency in Unified Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/31504)] | — |
| 2025 | ACL | **Express What You See: Can Multimodal LLMs Decode Visual Ciphers with Intuitive Semiosis Comprehension?** | [[paper](https://aclanthology.org/2025.findings-acl.660/)] | — |
| 2025 | CVPR | **F^3OCUS - Federated Finetuning of Vision-Language Foundation Models with Optimal Client Layer Updating Strategy via Multi-objective Meta-Heuristics** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Saha_F3OCUS_-_Federated_Finetuning_of_Vision-Language_Foundation_Models_with_Optimal_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Feature Decomposition-Recomposition in Large Vision-Language Model for Few-Shot Class-Incremental Learning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xue_Feature_Decomposition-Recomposition_in_Large_Vision-Language_Model_for_Few-Shot_Class-Incremental_Learning_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Finding Needles in Images: Can Multi-modal LLMs Locate Fine Details?** | [[paper](https://aclanthology.org/2025.acl-long.1152/)] | — |
| 2025 | CVPR | **FLAIR: VLM with Fine-grained Language-informed Image Representations** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xiao_FLAIR_VLM_with_Fine-grained_Language-informed_Image_Representations_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **FlashSloth : Lightning Multimodal Large Language Models via Embedded Visual Compression** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tong_FlashSloth__Lightning_Multimodal_Large_Language_Models_via_Embedded_Visual_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **FlightGPT: Towards Generalizable and Interpretable UAV Vision-and-Language Navigation with Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.338/)] | — |
| 2025 | ACL | **Forgotten Polygons: Multimodal Large Language Models are Shape-Blind** | [[paper](https://aclanthology.org/2025.findings-acl.620/)] | — |
| 2025 | ICML | **From Local Details to Global Context: Advancing Vision-Language Models with Attention-Based Selection** | [[paper](https://proceedings.mlr.press/v267/cai25d.html)] | — |
| 2025 | CVPR | **From Multimodal LLMs to Generalist Embodied Agents: Methods and Lessons** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Szot_From_Multimodal_LLMs_to_Generalist_Embodied_Agents_Methods_and_Lessons_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **From Specific-MLLMs to Omni-MLLMs: A Survey on MLLMs Aligned with Multi-modalities** | [[paper](https://aclanthology.org/2025.findings-acl.453/)] | — |
| 2025 | CVPR | **Galaxy Walker: Geometry-aware VLMs For Galaxy-scale Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_Galaxy_Walker_Geometry-aware_VLMs_For_Galaxy-scale_Understanding_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Gaze-VLM: Bridging Gaze and VLMs through Attention Regularization for Egocentric Understanding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ef72fa6579401ffff9da246a5014f055-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **GeoLLaVA-8K: Scaling Remote-Sensing Multimodal Large Language Models to 8K Resolution** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e95ef5c6ed4096c609e0b8b47ffaeb9b-Abstract-Conference.html)] | — |
| 2025 | ACL | **GlyphPattern: An Abstract Pattern Recognition for Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.63/)] | — |
| 2025 | NeurIPS | **GoalLadder: Incremental Goal Discovery with Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ad354d14271a70183418b53fbcb51235-Abstract-Conference.html)] | — |
| 2025 | ACL | **GUICourse: From General Vision Language Model to Versatile GUI Agent** | [[paper](https://aclanthology.org/2025.acl-long.1065/)] | — |
| 2025 | ACL | **HAIC: Improving Human Action Understanding and Generation with Better Captions for Multi-modal Large Language Models** | [[paper](https://aclanthology.org/2025.acl-long.501/)] | — |
| 2025 | ICLR | **Have the VLMs Lost Confidence? A Study of Sycophancy in VLMs** | [[paper](https://iclr.cc/virtual/2025/poster/30427)] | — |
| 2025 | CVPR | **HiRes-LLaVA: Restoring Fragmentation Input in High-Resolution Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_HiRes-LLaVA_Restoring_Fragmentation_Input_in_High-Resolution_Large_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **HoPE: Hybrid of Position Embedding for Long Context Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ee37d51b3c003d89acba2363dde256af-Abstract-Conference.html)] | — |
| 2025 | CVPR | **HoVLE: Unleashing the Power of Monolithic Vision-Language Models with Holistic Vision-Language Embedding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tao_HoVLE_Unleashing_the_Power_of_Monolithic_Vision-Language_Models_with_Holistic_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **HQ-CLIP: Leveraging Large Vision-Language Models to Create High-Quality Image-Text Datasets and CLIP Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wei_HQ-CLIP_Leveraging_Large_Vision-Language_Models_to_Create_High-Quality_Image-Text_Datasets_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **HRScene: How Far Are VLMs from Effective High-Resolution Image Understanding?** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_HRScene_How_Far_Are_VLMs_from_Effective_High-Resolution_Image_Understanding_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Human-centered Interactive Learning via MLLMs for Text-to-Image Person Re-identification** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Qin_Human-centered_Interactive_Learning_via_MLLMs_for_Text-to-Image_Person_Re-identification_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **IDA-VLM: Towards Movie Understanding via ID-Aware Large Vision-Language Model** | [[paper](https://iclr.cc/virtual/2025/poster/32091)] | — |
| 2025 | CVPR | **ImagineFSL: Self-Supervised Pretraining Matters on Imagined Base Set for VLM-based Few-shot Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_ImagineFSL_Self-Supervised_Pretraining_Matters_on_Imagined_Base_Set_for_VLM-based_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Img-Diff: Contrastive Data Synthesis for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Jiao_Img-Diff_Contrastive_Data_Synthesis_for_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **InImageTrans: Multimodal LLM-based Text Image Machine Translation** | [[paper](https://aclanthology.org/2025.findings-acl.1039/)] | — |
| 2025 | ACL | **Insight Over Sight: Exploring the Vision-Knowledge Conflicts in Multimodal LLMs** | [[paper](https://aclanthology.org/2025.acl-long.872/)] | — |
| 2025 | ICCV | **Interpretable Zero-Shot Learning with Locally-Aligned Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Interpretable_Zero-Shot_Learning_with_Locally-Aligned_Vision-Language_Model_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **JTD-UAV: MLLM-Enhanced Joint Tracking and Description Framework for Anti-UAV Systems** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_JTD-UAV_MLLM-Enhanced_Joint_Tracking_and_Description_Framework_for_Anti-UAV_Systems_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **Learning Invariant Causal Mechanism from Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/song25i.html)] | — |
| 2025 | NeurIPS | **Learning to Steer: Input-dependent Steering for Multimodal LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ea491e2d1c46686b8db5cd11154f5d2c-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Leveraging the Power of MLLMs for Gloss-Free Sign Language Translation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Kim_Leveraging_the_Power_of_MLLMs_for_Gloss-Free_Sign_Language_Translation_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Lifelong Knowledge Editing for Vision Language Models with Low-Rank Mixture-of-Experts** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_Lifelong_Knowledge_Editing_for_Vision_Language_Models_with_Low-Rank_Mixture-of-Experts_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **LlavaGuard: An Open VLM-based Framework for Safeguarding Vision Datasets and Models** | [[paper](https://proceedings.mlr.press/v267/helff25a.html)] | — |
| 2025 | EMNLP | **Locate-then-Merge: Neuron-Level Parameter Fusion for Mitigating Catastrophic Forgetting in Multimodal LLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.372/)] | — |
| 2025 | ACL | **Look & Mark: Leveraging Radiologist Eye Fixations and Bounding boxes in Multimodal Large Language Models for Chest X-ray Report Generation** | [[paper](https://aclanthology.org/2025.findings-acl.909/)] | — |
| 2025 | ACL | **LPOI: Listwise Preference Optimization for Vision Language Models** | [[paper](https://aclanthology.org/2025.acl-long.1302/)] | — |
| 2025 | ICML | **LV-XAttn: Distributed Cross-Attention for Long Visual Inputs in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/chang25c.html)] | — |
| 2025 | EMNLP | **M2Edit: Locate and Edit Multi-Granularity Knowledge in Multimodal Large Language Model** | [[paper](https://aclanthology.org/2025.emnlp-main.1478/)] | — |
| 2025 | ACL | **MapNav: A Novel Memory Representation via Annotated Semantic Maps for VLM-based Vision-and-Language Navigation** | [[paper](https://aclanthology.org/2025.acl-long.638/)] | — |
| 2025 | ICLR | **Mechanistic Interpretability Meets Vision Language Models: Insights and Limitations** | [[paper](https://iclr.cc/virtual/2025/poster/31330)] | — |
| 2025 | ICLR | **MIA-DPO: Multi-Image Augmented Direct Preference Optimization For Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28892)] | — |
| 2025 | ICCV | **MissRAG: Addressing the Missing Modality Challenge in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Pipoli_MissRAG_Addressing_the_Missing_Modality_Challenge_in_Multimodal_Large_Language_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Mitigating Visual Knowledge Forgetting in MLLM Instruction-tuning via Modality-decoupled Gradient Descent** | [[paper](https://aclanthology.org/2025.findings-emnlp.123/)] | — |
| 2025 | ICLR | **MLLM as Retriever: Interactively Learning Multimodal Retrieval for Embodied Agents** | [[paper](https://iclr.cc/virtual/2025/poster/30075)] | — |
| 2025 | ICLR | **MLLMs Know Where to Look: Training-free Perception of Small Visual Details with Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2025/poster/30449)] | — |
| 2025 | ICLR | **MM-EMBED: UNIVERSAL MULTIMODAL RETRIEVAL WITH MULTIMODAL LLMS** | [[paper](https://iclr.cc/virtual/2025/poster/28720)] | — |
| 2025 | ACL | **MM-R3: On (In-)Consistency of Vision-Language Models (VLMs)** | [[paper](https://aclanthology.org/2025.findings-acl.246/)] | — |
| 2025 | ICLR | **MME-RealWorld: Could Your Multimodal LLM Challenge High-Resolution Real-World Scenarios that are Difficult for Humans?** | [[paper](https://iclr.cc/virtual/2025/poster/28598)] | — |
| 2025 | ACL | **MMEvol: Empowering Multimodal Large Language Models with Evol-Instruct** | [[paper](https://aclanthology.org/2025.findings-acl.1009/)] | — |
| 2025 | CVPR | **MP-GUI: Modality Perception with MLLMs for GUI Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_MP-GUI_Modality_Perception_with_MLLMs_for_GUI_Understanding_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **mPLUG-Owl3: Towards Long Image-Sequence Understanding in Multi-Modal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28277)] | — |
| 2025 | CVPR | **Multi-Layer Visual Feature Fusion in Multimodal LLMs: Methods, Analysis, and Best Practices** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lin_Multi-Layer_Visual_Feature_Fusion_in_Multimodal_LLMs_Methods_Analysis_and_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Multimodal Large Language Model-Guided ISP Hyperparameter Optimization with Dynamic Preference Learning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Sun_Multimodal_Large_Language_Model-Guided_ISP_Hyperparameter_Optimization_with_Dynamic_Preference_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Multimodal Large Language Models for Text-rich Image Understanding: A Comprehensive Review** | [[paper](https://aclanthology.org/2025.findings-acl.1023/)] | — |
| 2025 | ICCV | **Multimodal LLM Guided Exploration and Active Mapping using Fisher Information** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_Multimodal_LLM_Guided_Exploration_and_Active_Mapping_using_Fisher_Information_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **MUSE-VL: Modeling Unified VLM through Semantic Discrete Encoding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xie_MUSE-VL_Modeling_Unified_VLM_through_Semantic_Discrete_Encoding_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **NegVQA: Can Vision Language Models Understand Negation?** | [[paper](https://aclanthology.org/2025.findings-acl.191/)] | — |
| 2025 | NeurIPS | **On Fairness of Unified Multimodal Large Language Model for Image Generation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d33e36e286131629c540fe0f0761f1f7-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Once-Tuning-Multiple-Variants: Tuning Once and Expanded as Multiple Vision-Language Model Variants** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yu_Once-Tuning-Multiple-Variants_Tuning_Once_and_Expanded_as_Multiple_Vision-Language_Model_Variants_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **One Last Attention for Your Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_One_Last_Attention_for_Your_Vision-Language_Model_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **OpenHOI: Open-World Hand-Object Interaction Synthesis with Multimodal Large Language Model** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f376f5dff6f6ec6364aea7a46ab49574-Abstract-Conference.html)] | — |
| 2025 | ACL | **OS Agents: A Survey on MLLM-based Agents for Computer, Phone and Browser Use** | [[paper](https://aclanthology.org/2025.acl-long.369/)] | — |
| 2025 | ICLR | **Pangea: A Fully Open Multilingual Multimodal LLM for 39 Languages** | [[paper](https://iclr.cc/virtual/2025/poster/29188)] | — |
| 2025 | CVPR | **PEACE: Empowering Geologic Map Holistic Understanding with MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_PEACE_Empowering_Geologic_Map_Holistic_Understanding_with_MLLMs_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Performance Gap in Entity Knowledge Extraction Across Modalities in Vision Language Models** | [[paper](https://aclanthology.org/2025.acl-long.1411/)] | — |
| 2025 | CVPR | **Period-LLM: Extending the Periodic Capability of Multimodal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Period-LLM_Extending_the_Periodic_Capability_of_Multimodal_Large_Language_Model_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Pointing to a Llama and Call it a Camel: On the Sycophancy of Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1020/)] | — |
| 2025 | ICML | **PoisonedEye: Knowledge Poisoning Attack on Retrieval-Augmented Generation based Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/zhang25da.html)] | — |
| 2025 | ICML | **Primitive Vision: Improving Diagram Understanding in MLLMs** | [[paper](https://proceedings.mlr.press/v267/zhang25n.html)] | — |
| 2025 | ICCV | **PUMA: Empowering Unified MLLM with Multi-granular Visual Generation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Fang_PUMA_Empowering_Unified_MLLM_with_Multi-granular_Visual_Generation_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Puzzled by Puzzles: When Vision-Language Models Can’t Take a Hint** | [[paper](https://aclanthology.org/2025.emnlp-main.1101/)] | — |
| 2025 | NeurIPS | **Quantifying Cross-Modality Memorization in Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bb7105a5b3ca662676ed77918644baeb-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Randomized Smoothing Meets Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1396/)] | — |
| 2025 | CVPR | **RAP: Retrieval-Augmented Personalization for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hao_RAP_Retrieval-Augmented_Personalization_for_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Re-Align: Aligning Vision Language Models via Retrieval-Augmented Direct Preference Optimization** | [[paper](https://aclanthology.org/2025.emnlp-main.121/)] | — |
| 2025 | ICLR | **REMEDY: Recipe Merging Dynamics in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28692)] | — |
| 2025 | ACL | **Response Wide Shut? Surprising Observations in Basic Vision Language Model Capabilities** | [[paper](https://aclanthology.org/2025.acl-long.1241/)] | — |
| 2025 | ICCV | **RMultiplex200K: Toward Reliable Multimodal Process Supervision for Visual Language Models on Telecommunications** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_RMultiplex200K_Toward_Reliable_Multimodal_Process_Supervision_for_Visual_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Routing Experts: Learning to Route Dynamic Experts in Existing Multi-modal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27884)] | — |
| 2025 | ICCV | **Safeguarding Vision-Language Models: Mitigating Vulnerabilities to Gaussian Noise in Perturbation-based Attacks** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Safeguarding_Vision-Language_Models_Mitigating_Vulnerabilities_to_Gaussian_Noise_in_Perturbation-based_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Same Task, Different Circuits: Disentangling Modality-Specific Mechanisms in VLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5fcd540792da599adf1b932624e98f1f-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Scaffolding Dexterous Manipulation with Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/862644b156e51c35dea5a7446d640b14-Abstract-Conference.html)] | — |
| 2025 | ACL | **Scalable Vision Language Model Training via High Quality Data Curation** | [[paper](https://aclanthology.org/2025.acl-long.1595/)] | — |
| 2025 | ICLR | **ScImage: How good are multimodal large language models at scientific text-to-image generation?** | [[paper](https://iclr.cc/virtual/2025/poster/27964)] | — |
| 2025 | EMNLP | **Self-Improvement in Multimodal Large Language Models: A Survey** | [[paper](https://aclanthology.org/2025.findings-emnlp.105/)] | — |
| 2025 | NeurIPS | **ShotBench: Expert-Level Cinematic Understanding in Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bc94f2e93a8b05573e8e787d35665ca6-Abstract-Conference.html)] | — |
| 2025 | ICML | **SK-VQA: Synthetic Knowledge Generation at Scale for Training Context-Augmented Multimodal LLMs** | [[paper](https://proceedings.mlr.press/v267/su25a.html)] | — |
| 2025 | CVPR | **SLADE: Shielding against Dual Exploits in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hossain_SLADE_Shielding_against_Dual_Exploits_in_Large_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **SnowMaster: Comprehensive Real-world Image Desnowing via MLLM with Multi-Model Feedback Optimization** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lai_SnowMaster_Comprehensive_Real-world_Image_Desnowing_via_MLLM_with_Multi-Model_Feedback_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Solving Token Gradient Conflict in Mixture-of-Experts for Large Vision-Language Model** | [[paper](https://iclr.cc/virtual/2025/poster/29390)] | — |
| 2025 | ICCV | **SparseMM: Head Sparsity Emerges from Visual Concept Responses in MLLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_SparseMM_Head_Sparsity_Emerges_from_Visual_Concept_Responses_in_MLLMs_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Structure-Aware Cooperative Ensemble Evolutionary Optimization on Combinatorial Problems with Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0cda0892c74edef6bc73e46a4480511f-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Structured Policy Optimization: Enhance Large Vision-Language Model via Self-referenced Dialogue** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Sun_Structured_Policy_Optimization_Enhance_Large_Vision-Language_Model_via_Self-referenced_Dialogue_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Symmetrical Visual Contrastive Optimization: Aligning Vision-Language Models with Minimal Contrastive Images** | [[paper](https://aclanthology.org/2025.acl-long.1462/)] | — |
| 2025 | ICLR | **Teaching Human Behavior Improves Content Understanding Abilities Of VLMs** | [[paper](https://iclr.cc/virtual/2025/poster/28866)] | — |
| 2025 | ACL | **Teaching Vision-Language Models to Ask: Resolving Ambiguity in Visual Questions** | [[paper](https://aclanthology.org/2025.acl-long.182/)] | — |
| 2025 | ICML | **Textural or Textual: How Vision-Language Models Read Text in Images** | [[paper](https://proceedings.mlr.press/v267/wang25bw.html)] | — |
| 2025 | ICLR | **The Labyrinth of Links: Navigating the Associative Maze of Multi-modal LLMs** | [[paper](https://iclr.cc/virtual/2025/poster/27924)] | — |
| 2025 | CVPR | **The Photographer's Eye: Teaching Multimodal Large Language Models to See, and Critique Like Photographers** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Qi_The_Photographers_Eye_Teaching_Multimodal_Large_Language_Models_to_See_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **Time-VLM: Exploring Multimodal Vision-Language Models for Augmented Time Series Forecasting** | [[paper](https://proceedings.mlr.press/v267/zhong25a.html)] | — |
| 2025 | ICCV | **Token Activation Map to Visually Explain Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Token_Activation_Map_to_Visually_Explain_Multimodal_LLMs_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Towards General Continuous Memory for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bb1eb100a213d2eddc45422afd1a28e5-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Towards Interpreting Visual Information Processing in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/29034)] | — |
| 2025 | NeurIPS | **Towards Self-Refinement of Vision-Language Models with Triangular Consistency** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/24966ec6bd42087ad050ad5a0fb689d6-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Towards Semantic Equivalence of Tokenization in Multimodal LLM** | [[paper](https://iclr.cc/virtual/2025/poster/28428)] | — |
| 2025 | EMNLP | **Towards Statistical Factuality Guarantee for Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.576/)] | — |
| 2025 | CVPR | **Towards Understanding How Knowledge Evolves in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Towards_Understanding_How_Knowledge_Evolves_in_Large_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **UI-Genie: A Self-Improving Approach for Iteratively Boosting MLLM-based Mobile GUI Agents** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dd1577afd396928ed64216f3f1fd5556-Abstract-Conference.html)] | — |
| 2025 | ICML | **Understanding Multimodal LLMs Under Distribution Shifts: An Information-Theoretic Approach** | [[paper](https://proceedings.mlr.press/v267/oh25a.html)] | — |
| 2025 | NeurIPS | **Unlabeled Data Improves Fine-Grained Image Zero-shot Classification with Multimodal LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6b7f9d9c1217a748391800871ff7d17d-Abstract-Conference.html)] | — |
| 2025 | ACL | **Unveiling Cultural Blind Spots: Analyzing the Limitations of mLLMs in Procedural Text Comprehension** | [[paper](https://aclanthology.org/2025.acl-long.987/)] | — |
| 2025 | EMNLP | **Unveiling Multimodal Processing: Exploring Activation Patterns in Multimodal LLMs for Interpretability and Efficiency** | [[paper](https://aclanthology.org/2025.findings-emnlp.478/)] | — |
| 2025 | CVPR | **Unveiling the Ignorance of MLLMs: Seeing Clearly, Answering Incorrectly** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Unveiling_the_Ignorance_of_MLLMs_Seeing_Clearly_Answering_Incorrectly_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Unveiling the Response of Large Vision-Language Models to Visually Absent Tokens** | [[paper](https://aclanthology.org/2025.emnlp-main.1092/)] | — |
| 2025 | ACL | **UQ-Merge: Uncertainty Guided Multimodal Large Language Model Merging** | [[paper](https://aclanthology.org/2025.findings-acl.73/)] | — |
| 2025 | ICCV | **UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_UrbanLLaVA_A_Multi-modal_Large_Language_Model_for_Urban_Intelligence_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **V-SEAM: Visual Semantic Editing and Attention Modulating for Causal Interpretability of Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.880/)] | — |
| 2025 | ICCV | **V2PE: Improving Multimodal Long-Context Capability of Vision-Language Models with Variable Visual Position Encoding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ge_V2PE_Improving_Multimodal_Long-Context_Capability_of_Vision-Language_Models_with_Variable_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Value-Spectrum: Quantifying Preferences of Vision-Language Models via Value Decomposition in Social Media Contexts** | [[paper](https://aclanthology.org/2025.acl-long.472/)] | — |
| 2025 | EMNLP | **VIBE: Can a VLM Read the Room?** | [[paper](https://aclanthology.org/2025.findings-emnlp.1252/)] | — |
| 2025 | ACL | **VISIAR: Empower MLLM for Visual Story Ideation** | [[paper](https://aclanthology.org/2025.findings-acl.945/)] | — |
| 2025 | NeurIPS | **Vision Function Layer in Multimodal LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/27c4e15d9af120d7fef04432c7db577f-Abstract-Conference.html)] | — |
| 2025 | ACL | **Vision Language Model Helps Private Information De-Identification in Vision Data** | [[paper](https://aclanthology.org/2025.findings-acl.236/)] | — |
| 2025 | ICLR | **Vision Language Models are In-Context Value Learners** | [[paper](https://iclr.cc/virtual/2025/poster/28853)] | — |
| 2025 | ACL | **Vision-aided Unsupervised Constituency Parsing with Multi-MLLM Debating** | [[paper](https://aclanthology.org/2025.findings-acl.353/)] | — |
| 2025 | ICCV | **Vision-Language Models Can't See the Obvious** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Huynh_Vision-Language_Models_Cant_See_the_Obvious_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Vision-Language Models Create Cross-Modal Task Representations** | [[paper](https://proceedings.mlr.press/v267/luo25c.html)] | — |
| 2025 | CVPR | **Vision-Language Models Do Not Understand Negation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Alhamoud_Vision-Language_Models_Do_Not_Understand_Negation_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Vision-Language Models Struggle to Align Entities across Modalities** | [[paper](https://aclanthology.org/2025.findings-acl.965/)] | — |
| 2025 | CVPR | **VisionArena: 230k Real World User-VLM Conversations with Preference Labels** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chou_VisionArena_230k_Real_World_User-VLM_Conversations_with_Preference_Labels_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Visual Chronicles: Using Multimodal LLMs to Analyze Massive Collections of Images** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Deng_Visual_Chronicles_Using_Multimodal_LLMs_to_Analyze_Massive_Collections_of_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Visual-Oriented Fine-Grained Knowledge Editing for MultiModal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zeng_Visual-Oriented_Fine-Grained_Knowledge_Editing_for_MultiModal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction** | [[paper](https://arxiv.org/abs/2501.01957)] [[code](https://github.com/VITA-MLLM/VITA)] | Nanjing University |
| 2025 | EMNLP | **VLM Is a Strong Reranker: Advancing Multimodal Retrieval-augmented Generation via Knowledge-enhanced Reranking and Noise-injected Training** | [[paper](https://aclanthology.org/2025.findings-emnlp.432/)] | — |
| 2025 | ACL | **VLM2-Bench: A Closer Look at How Well VLMs Implicitly Link Explicit Matching Visual Cues** | [[paper](https://aclanthology.org/2025.acl-long.372/)] | — |
| 2025 | ICLR | **VLM2Vec: Training Vision-Language Models for Massive Multimodal Embedding Tasks** | [[paper](https://iclr.cc/virtual/2025/poster/29555)] | — |
| 2025 | ICLR | **VLMaterial: Procedural Material Generation with Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27856)] | — |
| 2025 | NeurIPS | **VLMs can Aggregate Scattered Training Patches** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cb7943be26bb34f036c7e4068c490903-Abstract-Conference.html)] | — |
| 2025 | CVPR | **VLsI: Verbalized Layers-to-Interactions from Large to Small Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_VLsI_Verbalized_Layers-to-Interactions_from_Large_to_Small_Vision_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **WalkVLM: Aid Visually Impaired People Walking by Vision Language Model** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yuan_WalkVLM_Aid_Visually_Impaired_People_Walking_by_Vision_Language_Model_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Watch and Listen: Understanding Audio-Visual-Speech Moments with Multimodal LLM** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bbe0acd1ad5cf41bb87a484992a70cbd-Abstract-Conference.html)] | — |
| 2025 | ACL | **Weaving Context Across Images: Improving Vision-Language Models through Focus-Centric Visual Chains** | [[paper](https://aclanthology.org/2025.acl-long.1347/)] | — |
| 2025 | ICCV | **When Lighting Deceives: Exposing Vision-Language Models' Illumination Vulnerability Through Illumination Transformation Attack** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_When_Lighting_Deceives_Exposing_Vision-Language_Models_Illumination_Vulnerability_Through_Illumination_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **WISE: Weak-Supervision-Guided Step-by-Step Explanations for Multimodal LLMs in Image Classification** | [[paper](https://aclanthology.org/2025.emnlp-main.741/)] | — |
| 2025 | CVPR | **Words or Vision: Do Vision-Language Models Have Blind Faith in Text?** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Deng_Words_or_Vision_Do_Vision-Language_Models_Have_Blind_Faith_in_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **WSI-LLaVA: A Multimodal Large Language Model for Whole Slide Image** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liang_WSI-LLaVA_A_Multimodal_Large_Language_Model_for_Whole_Slide_Image_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Zero-Shot Fine-Grained Image Classification Using Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1280/)] | — |
| 2025 | EMNLP | **ZoomEye: Enhancing Multimodal LLMs with Human-Like Zooming Capabilities through Tree-Based Image Exploration** | [[paper](https://aclanthology.org/2025.emnlp-main.335/)] | — |
| 2025 | NeurIPS | **Zooming from Context to Cue: Hierarchical Preference Optimization for Multi-Image MLLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/007ec2ca7a2079de8e7e45102d9f0feb-Abstract-Conference.html)] | — |
| 2024 | ECCV | **BLINK: Multimodal Large Language Models Can See but Not Perceive** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2230)] | — |
| 2024 | ECCV | **BRAVE: Broadening the visual encoding of vision-language models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2001)] | — |
| 2024 | EMNLP | **Can visual language models resolve textual ambiguity with visual cues? Let visual puns tell you!** | [[paper](https://aclanthology.org/2024.emnlp-main.144/)] | — |
| 2024 | ECCV | **CAT: Enhancing Multimodal Large Language Model to Answer Questions in Dynamic Audio-Visual Scenarios** | [[paper](https://eccv.ecva.net/virtual/2024/poster/348)] | — |
| 2024 | ICLR | **CogVLM: Visual Expert for Pretrained Language Models** | [[paper](https://arxiv.org/abs/2311.03079)] [[code](https://github.com/THUDM/CogVLM)] | Tsinghua University |
| 2024 | ECCV | **Conceptual Codebook Learning for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2245)] | — |
| 2024 | EMNLP | **Decompose and Compare Consistency: Measuring VLMs’ Answer Reliability via Task-Decomposition Consistency Comparison** | [[paper](https://aclanthology.org/2024.emnlp-main.211/)] | — |
| 2024 | EMNLP | **Difficult Task Yes but Simple Task No: Unveiling the Laziness in Multimodal LLMs** | [[paper](https://aclanthology.org/2024.findings-emnlp.442/)] | — |
| 2024 | EMNLP | **EchoSight: Advancing Visual-Language Models with Wiki Knowledge** | [[paper](https://aclanthology.org/2024.findings-emnlp.83/)] | — |
| 2024 | EMNLP | **Employing Glyphic Information for Chinese Event Extraction with Vision-Language Model** | [[paper](https://aclanthology.org/2024.findings-emnlp.58/)] | — |
| 2024 | EMNLP | **Enhancing Fine-Grained Image Classifications via Cascaded Vision Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.102/)] | — |
| 2024 | EMNLP | **Exploring the Capability of Multimodal LLMs with Yonkoma Manga: The YManga Dataset and Its Challenging Tasks** | [[paper](https://aclanthology.org/2024.findings-emnlp.506/)] | — |
| 2024 | EMNLP | **Exploring the Potential of Multimodal LLM with Knowledge-Intensive Multimodal ASR** | [[paper](https://aclanthology.org/2024.findings-emnlp.776/)] | — |
| 2024 | EMNLP | **Finer: Investigating and Enhancing Fine-Grained Visual Concept Recognition in Large Vision Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.356/)] | — |
| 2024 | EMNLP | **Geneverse: A Collection of Open-source Multimodal Large Language Models for Genomic and Proteomic Research** | [[paper](https://aclanthology.org/2024.findings-emnlp.277/)] | — |
| 2024 | ECCV | **GENIXER: Empowering Multimodal Large Language Models as a Powerful Data Generator** | [[paper](https://eccv.ecva.net/virtual/2024/poster/367)] | — |
| 2024 | EMNLP | **If CLIP Could Talk: Understanding Vision-Language Model Representations Through Their Preferred Concept Descriptions** | [[paper](https://aclanthology.org/2024.emnlp-main.547/)] | — |
| 2024 | EMNLP | **In-Context Compositional Generalization for Large Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.996/)] | — |
| 2024 | EMNLP | **Infrared-LLaVA: Enhancing Understanding of Infrared Images in Multi-Modal Large Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.501/)] | — |
| 2024 | ECCV | **Instruction Tuning-free Visual Token Complement for Multimodal LLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/758)] | — |
| 2024 | CVPR | **InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks** | [[paper](https://arxiv.org/abs/2312.14238)] [[code](https://github.com/OpenGVLab/InternVL)] | Shanghai AI Laboratory |
| 2024 | EMNLP | **Kiss up, Kick down: Exploring Behavioral Changes in Multi-modal Large Language Models with Assigned Visual Personas** | [[paper](https://aclanthology.org/2024.emnlp-main.609/)] | — |
| 2024 | ECCV | **LLaMA-VID: An Image is Worth 2 Tokens in Large Language Models** | [[paper](https://arxiv.org/abs/2311.17043)] [[code](https://github.com/dvlab-research/LLaMA-VID)] | The Chinese University of Hong Kong |
| 2024 | ECCV | **LLMGA: Multimodal Large Language Model based Generation Assistant** | [[paper](https://eccv.ecva.net/virtual/2024/poster/535)] | — |
| 2024 | EMNLP | **Losing Visual Needles in Image Haystacks: Vision Language Models are Easily Distracted in Short and Long Contexts** | [[paper](https://aclanthology.org/2024.findings-emnlp.312/)] | — |
| 2024 | ECCV | **MathVerse: Does Your Multi-modal LLM Truly See the Diagrams in Visual Math Problems?** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1852)] | — |
| 2024 | EMNLP | **mDPO: Conditional Preference Optimization for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.460/)] | — |
| 2024 | ECCV | **Merlin: Empowering Multimodal LLMs with Foresight Minds** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1827)] | — |
| 2024 | ECCV | **MMBench: Is Your Multi-modal Model an All-around Player?** | [[paper](https://arxiv.org/abs/2307.06281)] [[code](https://github.com/open-compass/MMBench)] | Shanghai AI Laboratory |
| 2024 | EMNLP | **MMNeuron: Discovering Neuron-Level Domain-Specific Interpretation in Multimodal Large Language Model** | [[paper](https://aclanthology.org/2024.emnlp-main.387/)] | — |
| 2024 | EMNLP | **MobileVLM: A Vision-Language Model for Better Intra- and Inter-UI Understanding** | [[paper](https://aclanthology.org/2024.findings-emnlp.599/)] | — |
| 2024 | ICLR | **mPLUG-Owl: Modularization Empowers Large Language Models With Multimodality** | [[paper](https://arxiv.org/abs/2304.14178)] [[code](https://github.com/X-PLUG/mPLUG-Owl)] | DAMO Academy |
| 2024 | EMNLP | **MVP-Bench: Can Large Vision-Language Models Conduct Multi-level Visual Perception Like Humans?** | [[paper](https://aclanthology.org/2024.findings-emnlp.789/)] | — |
| 2024 | ECCV | **MyVLM: Personalizing VLMs for User-Specific Queries** | [[paper](https://eccv.ecva.net/virtual/2024/poster/764)] | — |
| 2024 | ECCV | **Open-Set Recognition in the Age of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/394)] | — |
| 2024 | EMNLP | **Query-based Cross-Modal Projector Bolstering Mamba Multimodal LLM** | [[paper](https://aclanthology.org/2024.findings-emnlp.827/)] | — |
| 2024 | EMNLP | **Self-Bootstrapped Visual-Language Model for Knowledge Selection and Question Answering** | [[paper](https://aclanthology.org/2024.emnlp-main.110/)] | — |
| 2024 | EMNLP | **Shaking Up VLMs: Comparing Transformers and Structured State Space Models for Vision & Language Modeling** | [[paper](https://aclanthology.org/2024.emnlp-main.793/)] | — |
| 2024 | EMNLP | **SnapNTell: Enhancing Entity-Centric Visual Question Answering with Retrieval Augmented Multimodal LLM** | [[paper](https://aclanthology.org/2024.findings-emnlp.14/)] | — |
| 2024 | ECCV | **SPHINX: A Mixer of Weights, Visual Embeddings and Image Scales for Multi-modal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/761)] | — |
| 2024 | ECCV | **SQ-LLaVA: Self-Questioning for Large Vision-Language Assistant** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2596)] | — |
| 2024 | ECCV | **Strengthening Multimodal Large Language Model with Bootstrapped Preference Optimization** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1993)] | — |
| 2024 | EMNLP | **SURf: Teaching Large Vision-Language Models to Selectively Utilize Retrieved Information** | [[paper](https://aclanthology.org/2024.emnlp-main.434/)] | — |
| 2024 | ECCV | **The First to Know: How Token Distributions Reveal Hidden Knowledge in Large Vision-Language Models?** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1115)] | — |
| 2024 | ECCV | **Towards Real-World Adverse Weather Image Restoration: Enhancing Clearness and Semantics with Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1435)] | — |
| 2024 | ECCV | **UniCode : Learning a Unified Codebook for Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1117)] | — |
| 2024 | EMNLP | **UniFashion: A Unified Vision-Language Model for Multimodal Fashion Retrieval and Generation** | [[paper](https://aclanthology.org/2024.emnlp-main.89/)] | — |
| 2024 | ECCV | **Unveiling Typographic Deceptions: Insights of the Typographic Vulnerability in Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1497)] | — |
| 2024 | EMNLP | **UOUO: Uncontextualized Uncommon Objects for Measuring Knowledge Horizons of Vision Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.369/)] | — |
| 2024 | ECCV | **Vary: Scaling up the Vision Vocabulary for Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2237)] | — |
| 2024 | EMNLP | **Visual Question Decomposition on Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.107/)] | — |
| 2024 | EMNLP | **Why do LLaVA Vision-Language Models Reply to Images in English?** | [[paper](https://aclanthology.org/2024.findings-emnlp.783/)] | — |
| 2024 | EMNLP | **With Ears to See and Eyes to Hear: Sound Symbolism Experiments with Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.167/)] | — |
| 2024 | ECCV | **X-Former: Unifying Contrastive and Reconstruction Learning for MLLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1118)] | — |
| 2023 | ICLR | **Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks** | [[paper](https://arxiv.org/abs/2208.10442)] [[code](https://github.com/microsoft/unilm/tree/master/beit3)] | Microsoft Research Asia |
| 2023 | NeurIPS | **InstructBLIP: Towards General-purpose Vision-Language Models With Instruction Tuning** | [[paper](https://arxiv.org/abs/2305.06500)] [[code](https://github.com/salesforce/LAVIS)] | Salesforce Research |
| 2023 | ICLR | **PaLI: A Jointly-Scaled Multilingual Language-Image Model** | [[paper](https://arxiv.org/abs/2209.06794)] | Google Research |
| 2023 | NeurIPS | **Visual Instruction Tuning** | [[paper](https://arxiv.org/abs/2304.08485)] [[code](https://github.com/haotian-liu/LLaVA)] | University of Wisconsin-Madison |
| 2022 | CVPR | **An Empirical Study of Training End-to-End Vision-and-Language Transformers** | [[paper](https://arxiv.org/abs/2111.02387)] [[code](https://github.com/zdou0830/METER)] | University of California, Los Angeles |
| 2022 | NeurIPS | **Flamingo: A Visual Language Model for Few-Shot Learning** | [[paper](https://arxiv.org/abs/2204.14198)] | DeepMind |
| 2022 | ICML | **OFA: Unifying Architectures, Tasks, and Modalities Through a Simple Sequence-to-Sequence Learning Framework** | [[paper](https://arxiv.org/abs/2202.03052)] [[code](https://github.com/OFA-Sys/OFA)] | Microsoft Research Asia |
| 2022 | ICLR | **SimVLM: Simple Visual Language Model Pretraining With Weak Supervision** | [[paper](https://arxiv.org/abs/2108.10904)] | Google Research |
| 2021 | AAAI | **ERNIE-ViL: Knowledge Enhanced Vision-Language Representations Through Scene Graph** | [[paper](https://arxiv.org/abs/2006.16934)] [[code](https://github.com/PaddlePaddle/ERNIE)] | Baidu |
| 2021 | CVPR | **VinVL: Revisiting Visual Representations in Vision-Language Models** | [[paper](https://arxiv.org/abs/2101.00529)] [[code](https://github.com/microsoft/scene_graph_benchmark)] | Microsoft Research |
| 2019 | NeurIPS | **ViLBERT: Pretraining Task-Agnostic Visiolinguistic Representations for Vision-and-Language Tasks** | [[paper](https://arxiv.org/abs/1908.02265)] [[code](https://github.com/facebookresearch/vilbert-multi-task)] | Facebook AI Research |

### Pre-training, Alignment, and Adaptation
_(195 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | ECCV | **AdaBoosting Text Prompts for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4284)] | — |
| 2026 | ICML | **Adaptive Token Refinement in Long-Tailed Large Vision-Language Models Fine-Tuning** | [[paper](https://proceedings.mlr.press/v306/miao26c.html)] | — |
| 2026 | CVPR | **Aligning What Vision-Language Models See and Perceive with Adaptive Information Flow** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Aligning_What_Vision-Language_Models_See_and_Perceive_with_Adaptive_Information_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Attention Alignment Between Humans and Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155371)] | — |
| 2026 | ICLR | **AttTok: Marrying Attribute Tokens with Generative Pre-trained Vision-Language Models towards Medical Image Understanding** | [[paper](https://iclr.cc/virtual/2026/poster/10009201)] | — |
| 2026 | ACL | **Beyond Cross-Modal Alignment: Measuring and Leveraging Modality Gap in Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.588/)] | — |
| 2026 | ECCV | **Beyond Disjoint Tasks: Towards More Natural Continual Learning for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3239)] | — |
| 2026 | NeurIPS | **Beyond Encoder Accumulation: Measuring Encoder Roles in Multi-Encoder VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/152266)] | — |
| 2026 | CVPR | **Beyond Graph Model: Reliable VLM Fine-Tuning via Random Graph Adapter** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_Beyond_Graph_Model_Reliable_VLM_Fine-Tuning_via_Random_Graph_Adapter_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **BiomedCCPL: Causal Conditional Prompt Learning for Biomedical Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cui_BiomedCCPL_Causal_Conditional_Prompt_Learning_for_Biomedical_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **BioVLM: Routing Prompts, Not Parameters, for Cross-Modality Generalization in Biomedical VLMs** | [[paper](https://aclanthology.org/2026.findings-acl.2036/)] | — |
| 2026 | NeurIPS | **C2FT: Enhancing Fine-Grained Perception in MLLMs via Confuse-then-Contrast Fine-Tuning** | [[paper](https://neurips.cc/virtual/2026/poster/151433)] | — |
| 2026 | EMNLP | **Canonical Color as a Lens into Concept Decodability in Vision Encoders and VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1291/)] | — |
| 2026 | ICLR | **CARPRT: Class-Aware Zero-Shot Prompt Reweighting for Vision-Language Model** | [[paper](https://iclr.cc/virtual/2026/poster/10011035)] | — |
| 2026 | CVPR | **CASPA: Graph-Structured Concept Anchors for Modality-Agnostic Adaptation in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chatterjee_CASPA_Graph-Structured_Concept_Anchors_for_Modality-Agnostic_Adaptation_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **CoPE: Continual Probe-guided Expansion for Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wang26le.html)] | — |
| 2026 | CVPR | **CoVFT: Context-aware Visual Fine-tuning for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_CoVFT_Context-aware_Visual_Fine-tuning_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Cross-Model Transfer Attacks against Large Vision-Language Models via Model Diversity Enrichment and Stochastic Parameter Sampling** | [[paper](https://neurips.cc/virtual/2026/poster/155497)] | — |
| 2026 | ECCV | **Curvature-Guided Mixing for MLLM Adaptation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5041)] | — |
| 2026 | ACL | **DaMo: Data Mixing Optimizer in Fine-tuning Multimodal LLMs for Mobile Phone Agents** | [[paper](https://aclanthology.org/2026.findings-acl.1439/)] | — |
| 2026 | ICML | **Data Selection for Fine-tuning Vision Language Models via Cross Modal Alignment Trajectories** | [[paper](https://proceedings.mlr.press/v306/naharas26a.html)] | — |
| 2026 | ICLR | **DAVE: A VLM Vision Encoder for Document Understanding and Web Agents** | [[paper](https://iclr.cc/virtual/2026/poster/10007757)] | — |
| 2026 | CVPR | **DeAR: Fine-Grained VLM Adaptation by Decomposing Attention Head Roles** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ma_DeAR_Fine-Grained_VLM_Adaptation_by_Decomposing_Attention_Head_Roles_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Deep Pre-Alignment for VLMs** | [[paper](https://proceedings.mlr.press/v306/yu26j.html)] | — |
| 2026 | CVPR | **DEVA: Fine-tuning Multimodal Large Language Models for Visual Perception Tasks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Das_DEVA_Fine-tuning_Multimodal_Large_Language_Models_for_Visual_Perception_Tasks_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **DICA: Dual-Indicator Guided Contrastive Alignment in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1933/)] | — |
| 2026 | ECCV | **DICE: Disentangled Instance-Class knowlEdge prompt tuning via SAE for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5616)] | — |
| 2026 | EMNLP | **Divide-and-Adapt: Fine-Tuning VLMs via Model Division and Routing** | [[paper](https://aclanthology.org/2026.emnlp-main.615/)] | — |
| 2026 | CVPR | **Do Vision-Language Models Leak What They Learn? Adaptive Token-Weighted Model Inversion Attacks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Nguyen_Do_Vision-Language_Models_Leak_What_They_Learn_Adaptive_Token-Weighted_Model_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **DSCA: Dynamic Subspace Concept Alignment for Lifelong VLM Editing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Das_DSCA_Dynamic_Subspace_Concept_Alignment_for_Lifelong_VLM_Editing_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Dual Feature-Relational Alignment for Transferable Targeted Attacks on MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/149920)] | — |
| 2026 | ECCV | **Dual-Generalization-aware Minimization for Continual Fine-Tuning of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3400)] | — |
| 2026 | NeurIPS | **Dual-Pronged LoRA: Achieving Near-Zero Forgetting and High-Performance Adaptation for MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/155469)] | — |
| 2026 | ECCV | **ECC: Encoder-Centric Corruption for Fine-Grained Vision in VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5759)] | — |
| 2026 | ICLR | **Enhanced Continual Learning of Vision-Language Models with Model Fusion** | [[paper](https://iclr.cc/virtual/2026/poster/10007297)] | — |
| 2026 | CVPR | **Enhancing Continual Learning of Vision-Language Models via Dynamic Prefix Weighting** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jang_Enhancing_Continual_Learning_of_Vision-Language_Models_via_Dynamic_Prefix_Weighting_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Enhancing Multimodal Large Language Models for Ancient Chinese Character Evolution Analysis via Glyph-Driven Fine-Tuning** | [[paper](https://aclanthology.org/2026.acl-long.1043/)] | — |
| 2026 | ICML | **Epistemic Uncertainty Quantification for Pre-trained VLMs via Riemannian Flow Matching** | [[paper](https://proceedings.mlr.press/v306/ju26b.html)] | — |
| 2026 | CVPR | **Experience Transfer for Multimodal LLM Agents in Minecraft Game** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Experience_Transfer_for_Multimodal_LLM_Agents_in_Minecraft_Game_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Exploring MLLM-Diffusion Information Transfer with MetaCanvas** | [[paper](https://neurips.cc/virtual/2026/poster/151074)] | — |
| 2026 | CVPR | **FedMPT: Federated Multi-Label Prompt Tuning of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_FedMPT_Federated_Multi-Label_Prompt_Tuning_of_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **GeMoE: Gating Entropy is All You Need for Uncertainty-aware Adaptive Routing in MoE-based Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5568)] | — |
| 2026 | CVPR | **Hyperbolic Relational Prompts for Intersectional Fairness in Medical VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Qian_Hyperbolic_Relational_Prompts_for_Intersectional_Fairness_in_Medical_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **InduceKV: Fixed-Footprint Continual Adaptation of Multimodal LLMs via Inducing KV Memories** | [[paper](https://neurips.cc/virtual/2026/poster/153680)] | — |
| 2026 | ECCV | **Inductive Visual Logic for Few-Shot Out-Of-Distribution Adaptation in VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3863)] | — |
| 2026 | ICLR | **Investigating Redundancy in Multimodal Large Language Models with Multiple Vision Encoders** | [[paper](https://iclr.cc/virtual/2026/poster/10008535)] | — |
| 2026 | ECCV | **Iterative Perceptual Alignment for VLMs via Deterministic Reconstruction Feedback** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5795)] | — |
| 2026 | ICML | **KODA: Contrastive Representation Comparison and Alignment for Vision-Language Foundation Models** | [[paper](https://proceedings.mlr.press/v306/wu26y.html)] | — |
| 2026 | ICLR | **Label-Free Mitigation of Spurious Correlations in VLMs using Sparse Autoencoders** | [[paper](https://iclr.cc/virtual/2026/poster/10009872)] | — |
| 2026 | CVPR | **LATA: Laplacian-Assisted Transductive Adaptation for Conformal Uncertainty in Medical VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bozorgtabar_LATA_Laplacian-Assisted_Transductive_Adaptation_for_Conformal_Uncertainty_in_Medical_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Learning from Itself: Mining Internal Knowledge from Vision Language Models for Continual Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Gong_Learning_from_Itself_Mining_Internal_Knowledge_from_Vision_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Leave My Images Alone: Preventing Multi-Modal Large Language Models from Analyzing Images via Visual Prompt Injection** | [[paper](https://aclanthology.org/2026.acl-long.72/)] | — |
| 2026 | CVPR | **LLMind: Bio-inspired Training-free Adaptive Visual Representations for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Debnath_LLMind_Bio-inspired_Training-free_Adaptive_Visual_Representations_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **M2Note: Continual Evolution of Vision Language Models via Mistake Notebook Learning** | [[paper](https://aclanthology.org/2026.emnlp-main.716/)] | — |
| 2026 | ICLR | **Memory-Free Continual Learning with Null Space Adaptation for Zero-Shot Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006940)] | — |
| 2026 | ICLR | **MergeTune: Continued Fine-Tuning of Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009969)] | — |
| 2026 | NeurIPS | **Mind the Heads: Topological Representation Alignment for Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/152687)] | — |
| 2026 | NeurIPS | **Mitigating Asymmetric Boundary Encroachment in Continual Learning of Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149958)] | — |
| 2026 | ICML | **MoDA: Modulation Adapter for Fine-Grained Visual Understanding in Instructional MLLMs** | [[paper](https://proceedings.mlr.press/v306/barrios26a.html)] | — |
| 2026 | ICLR | **Multimodal Prompt Optimization: Why Not Leverage Multiple Modalities for MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10009974)] | — |
| 2026 | NeurIPS | **Not Every Image Teaches Vision: Visual-Necessity-Gated Continual Learning for Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149631)] | — |
| 2026 | ICLR | **One Patch Doesn’t Fit All: Adaptive Patching for Native-Resolution Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007036)] | — |
| 2026 | CVPR | **ORION: ORthonormal Text Encoding for Universal VLM AdaptatION** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chakraborty_ORION_ORthonormal_Text_Encoding_for_Universal_VLM_AdaptatION_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Personalize Your Large Vision-language Models With In-context Prompt Tuning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5580)] | — |
| 2026 | ICLR | **pFedMMA: Personalized Federated Fine-Tuning with Multi-Modal Adapter for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008691)] | — |
| 2026 | ICLR | **Preserve and Sculpt: Manifold-Aligned Fine-tuning of Vision-Language Models for Few-Shot Learning** | [[paper](https://iclr.cc/virtual/2026/poster/10008824)] | — |
| 2026 | NeurIPS | **Progressive Pseudo-label Self-balancing Towards Unsupervised Vision-Language Models Adaptation** | [[paper](https://neurips.cc/virtual/2026/poster/150525)] [[code](https://github.com/siqin-seu/PPSB-NeurIPS-26)] | — |
| 2026 | EMNLP | **Prompts Without Evidence: How Neuroimaging Mentions Shift Clinical Vision-Language Model Predictions** | [[paper](https://aclanthology.org/2026.emnlp-main.2087/)] | — |
| 2026 | NeurIPS | **SAE++: Cascaded Sparse Autoencoders Learn Multi-Level Visual Concepts in Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/151133)] [[code](https://github.com/Wang-ML-Lab/sae-plus-plus)] | — |
| 2026 | ECCV | **SAMPLe: A Sharpness Aware Minimization based Optimizer for Prompt Learning in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5535)] | — |
| 2026 | ACL | **Scaling Law for Multimodal Large Language Model Supervised Fine-Tuning** | [[paper](https://aclanthology.org/2026.acl-long.603/)] | — |
| 2026 | ECCV | **SDSA: Shallow-Deep Squeezing Adapter for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4475)] | — |
| 2026 | ICML | **See, Act, Adapt: Active Perception for Unsupervised Cross-Domain Visual Adaptation via Personalized VLM-Guided Agent** | [[paper](https://proceedings.mlr.press/v306/tang26a.html)] | — |
| 2026 | ICLR | **Self-Aug: Query and Entropy Adaptive Decoding for Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008845)] | — |
| 2026 | NeurIPS | **SP$^2$ec: Adaptive Self-Speculative Decoding for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/150441)] | — |
| 2026 | EMNLP | **Stateful Visual Encoders for Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.707/)] | — |
| 2026 | ECCV | **Staying VIGILant: Mitigating Visual Laziness in MLLMs via Information-Theoretic Alignment** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4110)] | — |
| 2026 | NeurIPS | **Strong Helps Weak: Directional Cross-Modal Alignment Transfer in Multi-modal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153529)] | — |
| 2026 | ICLR | **Supervised Fine-Tuning or Contrastive Learning? Towards Better Multimodal LLM Reranking** | [[paper](https://iclr.cc/virtual/2026/poster/10011838)] | — |
| 2026 | NeurIPS | **The Alignment Illusion in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/156077)] | — |
| 2026 | ICML | **The Convergent Representation of Contrastive Vision-Language Models: Geometry, Modality Gap and Shared Space Alignment** | [[paper](https://proceedings.mlr.press/v306/yi26b.html)] | — |
| 2026 | ECCV | **To Adapt or Not to Adapt? Selective Adaptation for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3715)] | — |
| 2026 | CVPR | **TRANSPORTER: Transferring Visual Semantics from VLM Manifolds** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Stergiou_TRANSPORTER_Transferring_Visual_Semantics_from_VLM_Manifolds_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **TRivia: Self-supervised Fine-tuning of Vision-Language Models for Table Recognition** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_TRivia_Self-supervised_Fine-tuning_of_Vision-Language_Models_for_Table_Recognition_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **UltraViT: Latency-Optimized On-device Vision Encoder for Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4831)] | — |
| 2026 | CVPR | **Understanding Task Transfer in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sachdeva_Understanding_Task_Transfer_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **VEAttack: Downstream-agnostic Vision Encoder Attack against Large Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010112)] | — |
| 2026 | ACL | **VFA: Empowering Multilingual MLLMs via Vision-Free Adaptation** | [[paper](https://aclanthology.org/2026.acl-long.407/)] | — |
| 2026 | CVPR | **Vision-Language Model Guided Source-Free Domain Adaptation via Optimal Transport** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Vision-Language_Model_Guided_Source-Free_Domain_Adaptation_via_Optimal_Transport_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **VIVAS: Vitalizing Visual Perception in VLM Pre-training via Vision-language Unified Autoregressive Supervision** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4767)] | — |
| 2026 | ICLR | **VLM-Guided Adaptive Negative Prompting for Creative Generation** | [[paper](https://iclr.cc/virtual/2026/poster/10010161)] | — |
| 2026 | CVPR | **VLM-Guided Group Preference Alignment for Diffusion-based Human Mesh Recovery** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Shen_VLM-Guided_Group_Preference_Alignment_for_Diffusion-based_Human_Mesh_Recovery_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Wake up for Touch! Mask-isolated Tactile Alignment Learning in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5669)] | — |
| 2026 | EMNLP | **What Transfers from Text to Vision? Capability Scaling Laws and Transfer Dynamics for VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.2350/)] | — |
| 2025 | ICLR | **Adapting Multi-modal Large Language Model to Concept Drift From Pre-training Onwards** | [[paper](https://iclr.cc/virtual/2025/poster/29128)] | — |
| 2025 | NeurIPS | **Adaptive Gradient Masking for Balancing ID and MLLM-based Representations in Recommendation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/15163b538e6be5446614de2ecbbfa026-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Adaptive Parameter Selection for Tuning Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Adaptive_Parameter_Selection_for_Tuning_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **AdaV: Adaptive Text-visual Redirection for Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.258/)] | — |
| 2025 | ACL | **Advancing SMoE for Continuous Domain Adaptation of MLLMs: Adaptive Router and Domain-Specific Loss** | [[paper](https://aclanthology.org/2025.acl-long.1290/)] | — |
| 2025 | CVPR | **BiomedCoOp: Learning to Prompt for Biomedical Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Koleilat_BiomedCoOp_Learning_to_Prompt_for_Biomedical_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Boosting Knowledge Utilization in Multimodal Large Language Models via Adaptive Logits Fusion and Attention Reallocation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/34e1dbe95d34d7ebaf99b9bcaeb5b2be-Abstract-Conference.html)] | — |
| 2025 | ICLR | **C-CLIP: Multimodal Continual Learning for Vision-Language Model** | [[paper](https://iclr.cc/virtual/2025/poster/28116)] | — |
| 2025 | ICCV | **Causality-guided Prompt Learning for Vision-language Models via Visual Granulation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Gao_Causality-guided_Prompt_Learning_for_Vision-language_Models_via_Visual_Granulation_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **CF-VLM:CounterFactual Vision-Language Fine-tuning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/541b6d155146d142a5e10d787d1d430f-Abstract-Conference.html)] | — |
| 2025 | CVPR | **CL-MoE: Enhancing Multimodal Large Language Model with Dual Momentum Mixture-of-Experts for Continual Visual Question Answering** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Huai_CL-MoE_Enhancing_Multimodal_Large_Language_Model_with_Dual_Momentum_Mixture-of-Experts_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **DAMA: Data- and Model-aware Alignment of Multi-modal LLMs** | [[paper](https://proceedings.mlr.press/v267/lu25m.html)] | — |
| 2025 | ICCV | **Deciphering Cross-Modal Alignment in Large Vision-Language Models via Modality Integration Rate** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Huang_Deciphering_Cross-Modal_Alignment_in_Large_Vision-Language_Models_via_Modality_Integration_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Decoupled Proxy Alignment: Mitigating Language Prior Conflict for Multimodal Alignment in MLLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.1142/)] | — |
| 2025 | NeurIPS | **Domain Adaptive Hashing Retrieval via VLM Assisted Pseudo-Labeling and Dual Space Adaptation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c23ccf9eedf87e4380e92b75b24955bb-Abstract-Conference.html)] | — |
| 2025 | CVPR | **DPC: Dual-Prompt Collaboration for Tuning Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_DPC_Dual-Prompt_Collaboration_for_Tuning_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Draw-and-Understand: Leveraging Visual Prompts to Enable MLLMs to Comprehend What You Want** | [[paper](https://iclr.cc/virtual/2025/poster/29098)] | — |
| 2025 | ACL | **EAGLE: Expert-Guided Self-Enhancement for Preference Alignment in Pathology Large Vision-Language Model** | [[paper](https://aclanthology.org/2025.acl-long.711/)] | — |
| 2025 | ICLR | **Eagle: Exploring The Design Space for Multimodal LLMs with Mixture of Encoders** | [[paper](https://iclr.cc/virtual/2025/poster/29276)] | — |
| 2025 | ICLR | **Enhancing Vision-Language Model with Unmasked Token Alignment** | [[paper](https://iclr.cc/virtual/2025/poster/31500)] | — |
| 2025 | ICCV | **EVEv2: Improved Baselines for Encoder-Free Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Diao_EVEv2_Improved_Baselines_for_Encoder-Free_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **ExGra-Med: Extended Context Graph Alignment for Medical Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9df0a10002a16365d03792ee5098376d-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Exploiting the Asymmetric Uncertainty Structure of Pre-trained VLMs on the Unit Hypersphere** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/af835bd1b5b689c3f9d075ae5a15bf3e-Abstract-Conference.html)] | — |
| 2025 | ACL | **Exploring How Generative MLLMs Perceive More Than CLIP with the Same Vision Encoder** | [[paper](https://aclanthology.org/2025.acl-long.499/)] | — |
| 2025 | ICCV | **FDPT: Federated Discrete Prompt Tuning for Black-Box Visual-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_FDPT_Federated_Discrete_Prompt_Tuning_for_Black-Box_Visual-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Feast Your Eyes: Mixture-of-Resolution Adaptation for Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/31217)] | — |
| 2025 | ICCV | **FedMVP: Federated Multimodal Visual Prompt Tuning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Singha_FedMVP_Federated_Multimodal_Visual_Prompt_Tuning_for_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Focus on What Matters: Enhancing Medical Vision-Language Models with Automatic Attention Alignment Tuning** | [[paper](https://aclanthology.org/2025.acl-long.460/)] | — |
| 2025 | ICCV | **Generate, Transduct, Adapt: Iterative Transduction with VLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Saha_Generate_Transduct_Adapt_Iterative_Transduction_with_VLMs_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Guiding Cross-Modal Representations with MLLM Priors via Preference Alignment** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61fe084a10444333b3da0c1f4434d51e-Abstract-Conference.html)] | — |
| 2025 | ICML | **HealthGPT: A Medical Large Vision-Language Model for Unifying Comprehension and Generation via Heterogeneous Knowledge Adaptation** | [[paper](https://proceedings.mlr.press/v267/lin25n.html)] | — |
| 2025 | ACL | **HiDe-LLaVA: Hierarchical Decoupling for Continual Instruction Tuning of Multimodal Large Language Model** | [[paper](https://aclanthology.org/2025.acl-long.666/)] | — |
| 2025 | ICCV | **Hierarchical Cross-modal Prompt Learning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_Hierarchical_Cross-modal_Prompt_Learning_for_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Hints of Prompt: Enhancing Visual Representation for Multimodal LLMs in Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_Hints_of_Prompt_Enhancing_Visual_Representation_for_Multimodal_LLMs_in_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **HomoGraphAdapter: A Homogeneous Graph Neural Network as an Effective Adapter for Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1270/)] | — |
| 2025 | EMNLP | **ICG: Improving Cover Image Generation via MLLM-based Prompting and Personalized Preference Alignment** | [[paper](https://aclanthology.org/2025.emnlp-main.617/)] | — |
| 2025 | ICLR | **ImagineNav: Prompting Vision-Language Models as Embodied Navigator through Scene Imagination** | [[paper](https://iclr.cc/virtual/2025/poster/27914)] | — |
| 2025 | NeurIPS | **Improving Task-Specific Multimodal Sentiment Analysis with General MLLMs via Prompting** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/aae27ae30e303bfc93e4251f3ab530ad-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Instruction-Oriented Preference Alignment for Enhancing Multi-Modal Comprehension Capability of MLLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Instruction-Oriented_Preference_Alignment_for_Enhancing_Multi-Modal_Comprehension_Capability_of_MLLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Kernel-based Unsupervised Embedding Alignment for Enhanced Visual Representation in Vision-language Models** | [[paper](https://proceedings.mlr.press/v267/gong25b.html)] | — |
| 2025 | EMNLP | **Large Vision-Language Model Alignment and Misalignment: A Survey Through the Lens of Explainability** | [[paper](https://aclanthology.org/2025.findings-emnlp.90/)] | — |
| 2025 | ICML | **Learn from Downstream and Be Yourself in Multimodal Large Language Models Fine-Tuning** | [[paper](https://proceedings.mlr.press/v267/huang25q.html)] | — |
| 2025 | EMNLP | **LLM-empowered Dynamic Prompt Routing for Vision-Language Models Tuning under Long-Tailed Distributions** | [[paper](https://aclanthology.org/2025.findings-emnlp.799/)] | — |
| 2025 | ICLR | **Locality Alignment Improves Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28233)] | — |
| 2025 | EMNLP | **MAFMO: Multi-modal Adaptive Fusion with Meta-template Optimization for Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.953/)] | — |
| 2025 | EMNLP | **Merge then Realign: Simple and Effective Modality-Incremental Continual Learning for Multimodal LLMs** | [[paper](https://aclanthology.org/2025.emnlp-main.665/)] | — |
| 2025 | ICLR | **Mixture of Experts Made Personalized: Federated Prompt Learning for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27771)] | — |
| 2025 | ICML | **MM-RLHF: The Next Step Forward in Multimodal LLM Alignment** | [[paper](https://proceedings.mlr.press/v267/zhang25cs.html)] | — |
| 2025 | ICLR | **MM1.5: Methods, Analysis & Insights from Multimodal LLM Fine-tuning** | [[paper](https://iclr.cc/virtual/2025/poster/30222)] | — |
| 2025 | CVPR | **MMRL: Multi-Modal Representation Learning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_MMRL_Multi-Modal_Representation_Learning_for_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **MokA: Multimodal Low-Rank Adaptation for MLLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c8d606e3fd965d80c1dbfde63744cd2b-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Mono-InternVL: Pushing the Boundaries of Monolithic Multimodal Large Language Models with Endogenous Visual Pre-training** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Luo_Mono-InternVL_Pushing_the_Boundaries_of_Monolithic_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **NLPrompt: Noise-Label Prompt Learning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Pan_NLPrompt_Noise-Label_Prompt_Learning_for_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **OmniAlign-V: Towards Enhanced Alignment of MLLMs with Human Preference** | [[paper](https://aclanthology.org/2025.acl-long.906/)] | — |
| 2025 | EMNLP | **On Domain-Adaptive Post-Training for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.17/)] | — |
| 2025 | ACL | **OS-Kairos: Adaptive Interaction for MLLM-Powered GUI Agents** | [[paper](https://aclanthology.org/2025.findings-acl.348/)] | — |
| 2025 | CVPR | **Post-pre-training for Modality Alignment in Vision-Language Foundation Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yamaguchi_Post-pre-training_for_Modality_Alignment_in_Vision-Language_Foundation_Models_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **ProKeR: A Kernel Perspective on Few-Shot Adaptation of Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Bendou_ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Reflexive Guidance: Improving OoDD in Vision-Language Models via Self-Guided Image-Adaptive Concept Generation** | [[paper](https://iclr.cc/virtual/2025/poster/29663)] | — |
| 2025 | CVPR | **Reproducible Vision-Language Models Meet Concepts Out of Pre-Training** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_Reproducible_Vision-Language_Models_Meet_Concepts_Out_of_Pre-Training_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **SEA: Supervised Embedding Alignment for Token-Level Visual-Textual Integration in MLLMs** | [[paper](https://aclanthology.org/2025.emnlp-main.55/)] | — |
| 2025 | NeurIPS | **SharpZO: Hybrid Sharpness-Aware Vision Language Model Prompt Tuning via Forward-Only Passes** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d38c12d57b456fadbeaaaa541dfcafe4-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Should VLMs be Pre-trained with Image Data?** | [[paper](https://iclr.cc/virtual/2025/poster/29734)] | — |
| 2025 | ACL | **Single-to-mix Modality Alignment with Multimodal Large Language Model for Document Image Machine Translation** | [[paper](https://aclanthology.org/2025.acl-long.606/)] | — |
| 2025 | NeurIPS | **Sparse Autoencoders Learn Monosemantic Features in Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/89e83382abeee53b932a6df62edbf9cc-Abstract-Conference.html)] | — |
| 2025 | ICLR | **SV-RAG: LoRA-Contextualizing Adaptation of MLLMs for Long Document Understanding** | [[paper](https://iclr.cc/virtual/2025/poster/32102)] | — |
| 2025 | CVPR | **Synthetic Data is an Elegant GIFT for Continual Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Synthetic_Data_is_an_Elegant_GIFT_for_Continual_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **TAMP: Token-Adaptive Layerwise Pruning in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.359/)] | — |
| 2025 | CVPR | **Task Preference Optimization: Improving Multimodal Large Language Models with Vision Task Alignment** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yan_Task_Preference_Optimization_Improving_Multimodal_Large_Language_Models_with_Vision_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Task-Aware Clustering for Prompting Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hao_Task-Aware_Clustering_for_Prompting_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **Testing the Limits of Fine-Tuning for Improving Visual Cognition in Vision Language Models** | [[paper](https://proceedings.mlr.press/v267/schulze-buschoff25a.html)] | — |
| 2025 | NeurIPS | **Towards Building Model/Prompt-Transferable Attackers against Large Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fe5e73e8817e3b4d4d0a2b9a7396495f-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Towards Cross-modal Backward-compatible Representation Learning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Jang_Towards_Cross-modal_Backward-compatible_Representation_Learning_for_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Tree of Attributes Prompt Learning for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27861)] | — |
| 2025 | NeurIPS | **Uni-MuMER: Unified Multi-Task Fine-Tuning of Vision-Language Model for Handwritten Mathematical Expression Recognition** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bb992de895e886c2be79985835cb0ea4-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **VaMP: Variational Multi-Modal Prompt Learning for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/812e3f4ff9877b318689a22d81172cf3-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **ViFT: Towards Visual Instruction-Free Fine-tuning for Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.547/)] | — |
| 2025 | CVPR | **Vision-Language Model IP Protection via Prompt-based Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Vision-Language_Model_IP_Protection_via_Prompt-based_Learning_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **Vision-Language Model Selection and Reuse for Downstream Adaptation** | [[paper](https://proceedings.mlr.press/v267/tan25i.html)] | — |
| 2025 | NeurIPS | **You Only Communicate Once: One-shot Federated Low-Rank Adaptation of MLLM** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/58e6c003c9fb3992265005ff6aef1913-Abstract-Conference.html)] | — |
| 2024 | ECCV | **AdaShield: Safeguarding Multimodal Large Language Models from Structure-based Attack via Adaptive Shield Prompting** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1116)] | — |
| 2024 | EMNLP | **Advancing Vision-Language Models with Adapter Ensemble Strategies** | [[paper](https://aclanthology.org/2024.findings-emnlp.921/)] | — |
| 2024 | ECCV | **Attention Prompting on Image for Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2603)] | — |
| 2024 | ECCV | **Cascade Prompt Learning for Visual-Language Model Adaptation** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1130)] | — |
| 2024 | EMNLP | **Concept-skill Transferability-based Data Selection for Large Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.291/)] | — |
| 2024 | ECCV | **GalLop: Learning global and local prompts for vision-language models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1871)] | — |
| 2024 | CVPR | **Iterated Learning Improves Compositionality in Large Vision-Language Models** | [[paper](https://arxiv.org/abs/2404.02145)] | — |
| 2024 | EMNLP | **Medical Adaptation of Large Language and Vision-Language Models: Are We Making Progress?** | [[paper](https://aclanthology.org/2024.emnlp-main.677/)] | — |
| 2024 | ECCV | **MM1: Methods, Analysis & Insights from Multimodal LLM Pre-training** | [[paper](https://eccv.ecva.net/virtual/2024/poster/369)] | — |
| 2024 | EMNLP | **TransferCVLM: Transferring Cross-Modal Knowledge for Vision-Language Modeling** | [[paper](https://aclanthology.org/2024.findings-emnlp.975/)] | — |
| 2024 | ECCV | **uCAP: An Unsupervised Prompting Method for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2005)] | — |
| 2024 | EMNLP | **VLFeedback: A Large-Scale AI Feedback Dataset for Large Vision-Language Models Alignment** | [[paper](https://aclanthology.org/2024.emnlp-main.358/)] | — |
| 2023 | ICML | **BLIP-2: Bootstrapping Language-Image Pre-training With Frozen Image Encoders and Large Language Models** | [[paper](https://arxiv.org/abs/2301.12597)] [[code](https://github.com/salesforce/LAVIS)] | Salesforce Research |
| 2023 | CVPR | **EXIF as Language: Learning Cross-Modal Associations between Images and Camera Metadata** | [[paper](https://arxiv.org/abs/2301.04647)] | — |
| 2023 | ICLR | **VLMo: Unified Vision-Language Pre-Training With Mixture-of-Modality-Experts** | [[paper](https://arxiv.org/abs/2111.02358)] [[code](https://github.com/microsoft/unilm/tree/master/vlmo)] | Microsoft Research Asia |
| 2022 | ICML | **BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation** | [[paper](https://arxiv.org/abs/2201.12086)] [[code](https://github.com/salesforce/BLIP)] | Salesforce Research |
| 2021 | ICML | **Learning Transferable Visual Models From Natural Language Supervision** | [[paper](https://arxiv.org/abs/2103.00020)] [[code](https://github.com/openai/CLIP)] | OpenAI |
| 2021 | ICML | **Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision** | [[paper](https://arxiv.org/abs/2102.05918)] | Google Research |
| 2020 | ECCV | **Oscar: Object-Semantics Aligned Pre-training for Vision-Language Tasks** | [[paper](https://arxiv.org/abs/2004.06165)] [[code](https://github.com/microsoft/Oscar)] | Microsoft Research |
| 2020 | ECCV | **UNITER: UNiversal Image-TExt Representation Learning** | [[paper](https://arxiv.org/abs/1909.11740)] [[code](https://github.com/ChenRocks/UNITER)] | Microsoft Research |
| 2019 | EMNLP | **LXMERT: Learning Cross-Modality Encoder Representations from Transformers** | [[paper](https://arxiv.org/abs/1908.07490)] [[code](https://github.com/airsplay/lxmert)] | UNC Chapel Hill |

### Reasoning, Inference, and Test-Time Scaling
_(248 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | CVPR | **A Causal Marriage between VLM and IRM from Understanding to Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_A_Causal_Marriage_between_VLM_and_IRM_from_Understanding_to_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **ACTIVE-o3 : Empowering MLLMs with Active Perception via Pure Reinforcement Learning** | [[paper](https://proceedings.mlr.press/v306/zhu26bi.html)] | — |
| 2026 | ACL | **Addressing Overthinking in Large Vision-Language Models via Gated Perception-Reasoning Optimization** | [[paper](https://aclanthology.org/2026.findings-acl.215/)] | — |
| 2026 | ICLR | **Agentic Jigsaw Interaction Learning for Enhancing Visual Perception and Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011618)] | — |
| 2026 | NeurIPS | **AIM: Adaptive Interaction in Multi-Agent Debate for Multimodal LLM Inference** | [[paper](https://neurips.cc/virtual/2026/poster/152673)] [[code](https://github.com/Fanwei100/AIM)] | — |
| 2026 | NeurIPS | **An image is worth a thousand tasks: Verifiable Compositional Reasoning over Images for VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/139787)] | — |
| 2026 | ECCV | **AnE: Pushing the Reasoning Frontier of Multimodal LLMs via Anchor Evolution** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4173)] | — |
| 2026 | ICML | **Are Tools Always Beneficial? Learning to Invoke Tools Adaptively for Dual-Mode Multimodal LLM Reasoning** | [[paper](https://proceedings.mlr.press/v306/ma26ay.html)] | — |
| 2026 | NeurIPS | **ASSET: Acquisition-Sensitive Subspace Estimation for Test-Time Adaptation of Medical VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153026)] | — |
| 2026 | ECCV | **ATP-Bench: Towards the Agentic Tool Planning for MLLM Interleaved Generation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3485)] | — |
| 2026 | NeurIPS | **Beyond Global Alignment: Structured Compositional Reasoning for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155609)] [[code](https://github.com/Zhoujun-Ye/DELTA)] | — |
| 2026 | ACL | **Beyond the Panorama: Training-Free Hierarchical Perception-Reasoning for Fine-Grained Vision in MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.1409/)] | — |
| 2026 | ICML | **Beyond VLM-Based Rewards: Diffusion-Native Latent Reward Modeling** | [[paper](https://proceedings.mlr.press/v306/liu26fh.html)] | — |
| 2026 | ICLR | **Bilateral Information-aware Test-time Adaptation for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006769)] | — |
| 2026 | CVPR | **BOP-ASK: Object-Interaction Reasoning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bhat_BOP-ASK_Object-Interaction_Reasoning_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **BrepCoder: A Unified Multimodal Large Language Model for Multi-task B-rep Reasoning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4696)] | — |
| 2026 | ECCV | **Bridging Visual Representation and Reinforcement Learning from Verifiable Rewards in Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3613)] | — |
| 2026 | ICLR | **Cat-PO: Cross-modal Adaptive Token-rewards for Preference Optimization in Truthful Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10007977)] | — |
| 2026 | ECCV | **Chain-of-Visual-Thought: Teaching VLMs to See and Think Better with Continuous Visual Tokens** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4447)] | — |
| 2026 | ACL | **CheMM-R1: Enhancing Chemical Structure Recognition and Elucidation with Reasoning Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1341/)] | — |
| 2026 | ECCV | **Circuit-MLLM: Topological Logic-Guided Latent-Space Visual Reasoning for Circuit Schematic Understanding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4463)] | — |
| 2026 | CVPR | **CodeDance: A Dynamic Tool-integrated MLLM for Executable Visual Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Song_CodeDance_A_Dynamic_Tool-integrated_MLLM_for_Executable_Visual_Reasoning_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Condensed Test-Time Adaptation of VLMs for Action Recognition** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ge_Condensed_Test-Time_Adaptation_of_VLMs_for_Action_Recognition_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Context-Aware Reasoner: Enhancing Contextual Reasoning in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/zheng26ah.html)] | — |
| 2026 | ICML | **CoRe: Combined Rewards with Vision-Language Model Feedback for Preference-Aligned Reinforcement Learning** | [[paper](https://proceedings.mlr.press/v306/ni26d.html)] | — |
| 2026 | ECCV | **CrossView: Can Vision-Language Models Reason Across Cameras?** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5961)] | — |
| 2026 | EMNLP | **Decompose, Look, and Reason: Reinforced Latent Reasoning for VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.64/)] | — |
| 2026 | ECCV | **DH-VLM: Dual-Horizon Cooperative Latent Reasoning for Autonomous Driving** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5819)] | — |
| 2026 | ICML | **Diversity Matters: Revisiting Test-Time Compute in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/tong26f.html)] | — |
| 2026 | ICML | **Does Reasoning Improve Seeing? Understanding When Vision-Language Models Benefit from Thinking** | [[paper](https://proceedings.mlr.press/v306/bi26d.html)] | — |
| 2026 | ACL | **Does RLVR Extend Reasoning Boundaries? Investigating Capability Expansion in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.2102/)] | — |
| 2026 | ICLR | **DriveAgent-R1: Advancing VLM-based Autonomous Driving with Active Perception and Hybrid Thinking** | [[paper](https://iclr.cc/virtual/2026/poster/10007182)] | — |
| 2026 | ECCV | **Dual Distribution Estimation for Zero-shot Noisy Test-Time Adaptation with VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3144)] | — |
| 2026 | ICLR | **Empowering Small VLMs to Think with Dynamic Memorization and Exploration** | [[paper](https://iclr.cc/virtual/2026/poster/10007260)] | — |
| 2026 | ICML | **Enhancing Multi-Modal LLMs Reasoning via Difficulty-Aware Group Normalization** | [[paper](https://proceedings.mlr.press/v306/li26ap.html)] | — |
| 2026 | NeurIPS | **Fill the GAP: A Granular Alignment Paradigm for Visual Reasoning in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149180)] [[code](https://github.com/Qwen-Applications/GAP)] | — |
| 2026 | ICLR | **Fine-R1: Make Multi-modal LLMs Excel in Fine-Grained Visual Recognition by Chain-of-Thought Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10007729)] | — |
| 2026 | ICLR | **Flatness Guided Test-Time Adaptation for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009429)] | — |
| 2026 | ECCV | **Focusing by Contrastive Attention: Enhancing VLMs' Visual Reasoning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5359)] | — |
| 2026 | ECCV | **Foveated Reasoning: Stateful, Action-based Visual Focusing for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3608)] | — |
| 2026 | CVPR | **From Intuition to Investigation: A Tool-Augmented Reasoning MLLM Framework for Generalizable Face Anti-Spoofing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_From_Intuition_to_Investigation_A_Tool-Augmented_Reasoning_MLLM_Framework_for_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **From Prompts to Tokens: Internalizing Causal Supervision in Vision-Language Model for Multi-Image Causal Reasoning** | [[paper](https://proceedings.mlr.press/v306/yu26w.html)] | — |
| 2026 | ICML | **From Seeing to Thinking: Decoupling Perception and Reasoning Improves Post-Training of Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wu26f.html)] | — |
| 2026 | ACL | **GaLa: Hypergraph-Guided Visual Language Models for Procedural Planning** | [[paper](https://aclanthology.org/2026.findings-acl.980/)] | — |
| 2026 | ICLR | **Game-RL: Synthesizing Multimodal Verifiable Game Data to Boost VLMs' General Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10008360)] | — |
| 2026 | NeurIPS | **GeLVR: Geometry-Consistent Latent Visual Reasoning in Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/150448)] | — |
| 2026 | ICML | **GenAlign: Towards Unified Alignment Framework of MLLMs via Generative Reward Model** | [[paper](https://proceedings.mlr.press/v306/zhang26hq.html)] | — |
| 2026 | ICML | **GeoReward: Mitigating Contextual Variable Overestimation in Vision-Language Models for Cross-Market Preference Prediction** | [[paper](https://proceedings.mlr.press/v306/liu26e.html)] | — |
| 2026 | ACL | **GrAInS: Gradient-based Attribution for Inference-Time Steering of LLMs and VLMs** | [[paper](https://aclanthology.org/2026.acl-long.2159/)] | — |
| 2026 | ICLR | **GUI-Shift: Enhancing VLM-Based GUI Agents through Self-supervised Reinforcement Learning** | [[paper](https://iclr.cc/virtual/2026/poster/10009851)] | — |
| 2026 | CVPR | **Harnessing Chain-of-Thought Reasoning in Multimodal Large Language Models for Face Anti-Spoofing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Harnessing_Chain-of-Thought_Reasoning_in_Multimodal_Large_Language_Models_for_Face_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **HiDe: Rethinking The Zoom-IN method in High Resolution MLLMs via Hierarchical Decoupling** | [[paper](https://proceedings.mlr.press/v306/liu26bc.html)] | — |
| 2026 | ECCV | **Hybrid Advantage Estimation with Unified Critic for VLM Agentic Reinforcement Learning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3403)] | — |
| 2026 | ECCV | **Improving Reasoning in Vision-Language Models via Perception Verified Self-Training** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4944)] | — |
| 2026 | CVPR | **Improving Vision-language Models with Perception-centric Process Reward Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Min_Improving_Vision-language_Models_with_Perception-centric_Process_Reward_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Injecting Distributional Awareness into MLLMs via Reinforcement Learning for Deep Imbalanced Regression** | [[paper](https://proceedings.mlr.press/v306/du26j.html)] | — |
| 2026 | ACL | **InquireMobile: Teaching VLM-based Mobile Agent to Request Human Assistance via Reinforcement Fine-Tuning** | [[paper](https://aclanthology.org/2026.acl-long.1487/)] | — |
| 2026 | EMNLP | **Latent Ordinal Evidence, Misaligned Outputs: Inference-Time Ordinal Lens Alignment for Multimodal LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.927/)] | — |
| 2026 | ICML | **Learning to Memorize with Attributive and Associative Memory for Online Test-Time Adaptation of Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zhang26gj.html)] | — |
| 2026 | NeurIPS | **Learning When to Think: Dual-Reference Offline Optimization for Adaptive VLM Reasoning** | [[paper](https://neurips.cc/virtual/2026/poster/149100)] | — |
| 2026 | CVPR | **Let VLMs Grade Their Own Thoughts: A Self-Quantification Approach to Reasoning-Aware Reward Modeling** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xi_Let_VLMs_Grade_Their_Own_Thoughts_A_Self-Quantification_Approach_to_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Locating and Repairing Domain Shift in VLM Trajectory Planning** | [[paper](https://neurips.cc/virtual/2026/poster/156081)] | — |
| 2026 | ICLR | **Long-tailed Test-Time Adaptation for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007886)] | — |
| 2026 | ECCV | **Look Less, Think Faster: Joint Token-Compute Adaptation for Multimodal LLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3807)] | — |
| 2026 | NeurIPS | **MaRiO: Multi-agent Collaborative Reasoning via Shared Observations in MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/139083)] | — |
| 2026 | ICLR | **Math Blind: Failures in Diagram Understanding Undermine Reasoning in MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10009459)] | — |
| 2026 | NeurIPS | **MedVIGOR: Visual Evidence Internalization for Observation-Driven Reasoning in Medical VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/150235)] | — |
| 2026 | ICLR | **MIMIC-Bench: Exploring the User-Like Thinking and Mimicking Capabilities of Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010233)] | — |
| 2026 | CVPR | **MindPower: Enabling Theory-of-Mind Reasoning in VLM-based Embodied Agents** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_MindPower_Enabling_Theory-of-Mind_Reasoning_in_VLM-based_Embodied_Agents_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **MoE-GRPO: Optimizing Mixture-of-Experts via Reinforcement Learning in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ko_MoE-GRPO_Optimizing_Mixture-of-Experts_via_Reinforcement_Learning_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **MomaGraph: State-Aware Unified Scene Graphs with Vision-Language Models for Embodied Task Planning** | [[paper](https://iclr.cc/virtual/2026/poster/10011623)] | — |
| 2026 | ICLR | **More Thought, Less Accuracy? On the Dual Nature of Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008938)] | — |
| 2026 | ACL | **MuSe: Multi-Stage Graph Reasoning via Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.476/)] | — |
| 2026 | ICLR | **On Discriminative vs. Generative classifiers: Rethinking MLLMs for Action Understanding** | [[paper](https://iclr.cc/virtual/2026/poster/10007302)] | — |
| 2026 | ECCV | **On Test-Time Scaling for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4216)] | — |
| 2026 | ICLR | **Perception-R1: Advancing Multimodal Reasoning Capabilities of MLLMs via Visual Perception Reward** | [[paper](https://iclr.cc/virtual/2026/poster/10010085)] | — |
| 2026 | CVPR | **POINTS-Long: Adaptive Dual-Mode Visual Reasoning in MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_POINTS-Long_Adaptive_Dual-Mode_Visual_Reasoning_in_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **PointThinker: Point-Incentivized Parallel Thinking for Multimodal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_PointThinker_Point-Incentivized_Parallel_Thinking_for_Multimodal_Large_Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Position: Multimodal Large Language Models Can Significantly Advance Scientific Reasoning** | [[paper](https://aclanthology.org/2026.findings-acl.1228/)] | — |
| 2026 | ICML | **Position: Your VLM May Not Be Thinking with Interleaved Images** | [[paper](https://proceedings.mlr.press/v306/yang26ed.html)] | — |
| 2026 | ECCV | **Probe, Anchor, and Amend: Active Test-Time Adaptation of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5393)] | — |
| 2026 | ACL | **ProgressLM: Towards Progress Reasoning in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.516/)] | — |
| 2026 | ICML | **Prototype-Based Test-Time Adaptation of Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/huang26cc.html)] | — |
| 2026 | CVPR | **R-4B: Incentivizing General-Purpose Auto-Thinking in MLLMs via Bi-Mode Annealing and Reinforce Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_R-4B_Incentivizing_General-Purpose_Auto-Thinking_in_MLLMs_via_Bi-Mode_Annealing_and_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Read It Back: Pretrained MLLMs Are Zero-shot Reward Models for Text-to-Image Generation** | [[paper](https://neurips.cc/virtual/2026/poster/155394)] | — |
| 2026 | ICLR | **Reasoning-Driven Multimodal LLM for Domain Generalization** | [[paper](https://iclr.cc/virtual/2026/poster/10007301)] | — |
| 2026 | CVPR | **ReasonX: MLLM-Guided Intrinsic Image Decomposition** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Dirik_ReasonX_MLLM-Guided_Intrinsic_Image_Decomposition_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Recurrent Reasoning with Vision-Language Models for Estimating Long-Horizon Embodied Task Progress** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Recurrent_Reasoning_with_Vision-Language_Models_for_Estimating_Long-Horizon_Embodied_Task_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Rethinking Intermediate Representation for VLM-based Robot Manipulation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tang_Rethinking_Intermediate_Representation_for_VLM-based_Robot_Manipulation_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Rethinking Model Selection in VLM Through the Lens of Gromov-Wasserstein Distance** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Rethinking_Model_Selection_in_VLM_Through_the_Lens_of_Gromov-Wasserstein_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Rethinking Projector Training in Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153944)] | — |
| 2026 | NeurIPS | **Rethinking the Mixture of Vision Encoders Paradigm for Enhanced Visual Understanding in Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/156791)] | — |
| 2026 | NeurIPS | **Rethinking Visual Attribution for Chest X-ray Reasoning in Large Vision Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/151683)] | — |
| 2026 | CVPR | **RetouchIQ: MLLM Agents for Instruction-Based Image Retouching with Generalist Reward** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_RetouchIQ_MLLM_Agents_for_Instruction-Based_Image_Retouching_with_Generalist_Reward_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **RoboReason: Boosting Robotics-Relevant VLM Reasoning Through Scalable Data Generation** | [[paper](https://aclanthology.org/2026.emnlp-main.2384/)] | — |
| 2026 | ICML | **RuCL: Stratified Rubric-Based Curriculum Learning for Multimodal Large Language Model Reasoning** | [[paper](https://proceedings.mlr.press/v306/chen26bk.html)] | — |
| 2026 | CVPR | **Scaling Agentic Reinforcement Learning for Tool-Integrated Reasoning in VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_Scaling_Agentic_Reinforcement_Learning_for_Tool-Integrated_Reasoning_in_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Scene Graph Thinking: Reinforcing Structured Visual Reasoning for Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/yang26ck.html)] | — |
| 2026 | ICML | **See First, Reason Later: Mutual Information-Guided Reinforcement Learning for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zhang26gu.html)] | — |
| 2026 | CVPR | **See Further, Think Deeper: Advancing VLM's Reasoning Ability with Low-level Visual Cues and Reflection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_See_Further_Think_Deeper_Advancing_VLMs_Reasoning_Ability_with_Low-level_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Seeing Clearly, Reasoning Confidently: Plug-and-Play Remedies for Vision Language Model Blindness** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_Seeing_Clearly_Reasoning_Confidently_Plug-and-Play_Remedies_for_Vision_Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Seeing Without Understanding: Disentangling Perception, Reasoning, and Simulation in VLM Gameplay** | [[paper](https://proceedings.mlr.press/v306/jin26a.html)] | — |
| 2026 | CVPR | **SenseSearch: Empowering Vision-Language Models with High-Resolution Agentic Search-Reasoning via Reinforcement Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chng_SenseSearch_Empowering_Vision-Language_Models_with_High-Resolution_Agentic_Search-Reasoning_via_Reinforcement_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Similarity Is Not Logic: Factored Inference for Dual-Encoder Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/alshehri26a.html)] | — |
| 2026 | CVPR | **SIMPACT: Simulation-Enabled Action Planning using Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_SIMPACT_Simulation-Enabled_Action_Planning_using_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Simulation to Rules: A Dual-VLM Framework for Formal Visual Planning** | [[paper](https://iclr.cc/virtual/2026/poster/10011254)] | — |
| 2026 | NeurIPS | **Sketch Then Paint: Hierarchical Reinforcement Learning for Diffusion Multi-Modal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155890)] | — |
| 2026 | ICLR | **SophiaVL-R1: Reinforcing MLLMs Reasoning with Thinking Reward** | [[paper](https://iclr.cc/virtual/2026/poster/10011891)] | — |
| 2026 | ICML | **SPARC: Separating Perception And Reasoning Circuits for Test-time Scaling of VLMs** | [[paper](https://proceedings.mlr.press/v306/avogaro26a.html)] | — |
| 2026 | ECCV | **SPOT-E: Test-Time Entropy Shaping with Visual Spotlights for Frozen VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3388)] | — |
| 2026 | NeurIPS | **StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning** | [[paper](https://neurips.cc/virtual/2026/poster/139814)] | — |
| 2026 | EMNLP | **Subspace Alignment for Vision-Language Model Test-time Adaptation** | [[paper](https://aclanthology.org/2026.emnlp-main.643/)] | — |
| 2026 | EMNLP | **SurgMind-R1: Overcoming Reasoning Collapse in Surgical Vision-Language Models via Reinforcement Learning** | [[paper](https://aclanthology.org/2026.emnlp-main.739/)] | — |
| 2026 | ECCV | **Syn-GRPO: Self-Evolving Data Synthesis for MLLM Perception Reasoning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5711)] | — |
| 2026 | CVPR | **TableMix: Enhancing Multimodal Table Reasoning in MLLMs from a Data-Centric Perspective** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_TableMix_Enhancing_Multimodal_Table_Reasoning_in_MLLMs_from_a_Data-Centric_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Taming CoT Obfuscation in VLMs: From Mechanistic Evidence to Activation-Level Enforcement** | [[paper](https://neurips.cc/virtual/2026/poster/149760)] | — |
| 2026 | NeurIPS | **Teaching VLMs What to Say, Not How to Reason: Rethinking Counterfactual Reasoning in Autonomous Driving** | [[paper](https://neurips.cc/virtual/2026/poster/148659)] | — |
| 2026 | ECCV | **The Cost of Reasoning: Chain-of-Thought Induces Overconfidence in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4513)] | — |
| 2026 | ICML | **The Perceptual Bandwidth Bottleneck in Vision-Language Models: Active Visual Reasoning via Sequential Experimental Design** | [[paper](https://proceedings.mlr.press/v306/liu26an.html)] | — |
| 2026 | EMNLP | **Think, Look, and Revise: Inconsistency-Aware Visual Self-Correction in MLLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.106/)] | — |
| 2026 | ECCV | **Thinking Ahead: Foresight Intelligence in MLLMs and World Model** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4277)] | — |
| 2026 | NeurIPS | **ThinkJEPA: Empowering Latent World Models with Large Vision-Language Reasoning Model** | [[paper](https://neurips.cc/virtual/2026/poster/150698)] | — |
| 2026 | ICLR | **Through the Lens of Contrast: Self-Improving Visual Reasoning in VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008759)] | — |
| 2026 | EMNLP | **To Answer or Not to Answer? Reliability-Oriented Reinforcement Learning for Visual Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2342/)] | — |
| 2026 | ACL | **Token-level Inference-Time Alignment for Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1253/)] | — |
| 2026 | NeurIPS | **Touch-R1: Reinforcing Touch Reasoning in MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/149345)] | — |
| 2026 | ICML | **Towards Multimodal Large Language Models with Both Training and Inference Efficiency** | [[paper](https://proceedings.mlr.press/v306/yuan26c.html)] | — |
| 2026 | ECCV | **Towards Purified Multi-Label Test-Time Adaptation of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3924)] | — |
| 2026 | NeurIPS | **Training-Free Active Test-Time Adaptation for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153883)] [[code](https://github.com/kaist-dmlab/ACTOR)] | — |
| 2026 | CVPR | **TTRV: Test-Time Reinforcement Learning for Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Singh_TTRV_Test-Time_Reinforcement_Learning_for_Vision_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Understanding the Effects of Distractors on Reasoning Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1114/)] | — |
| 2026 | NeurIPS | **UniVLR: Unifying Text and Vision in Visual Latent Reasoning for Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/156120)] [[code](https://github.com/Warrenustc1958/UniVLR)] | — |
| 2026 | NeurIPS | **VICO: Visual Environments Co-Evolving for Vision-Language Model Reasoning** | [[paper](https://neurips.cc/virtual/2026/poster/151290)] | — |
| 2026 | ICML | **Vision Language Models Cannot Reason About Physical Transformation** | [[paper](https://proceedings.mlr.press/v306/luo26n.html)] | — |
| 2026 | ICML | **Vision-aligned Latent Reasoning for Multi-modal Large Language Model** | [[paper](https://proceedings.mlr.press/v306/jeon26c.html)] | — |
| 2026 | ICLR | **Vision-R1: Incentivizing Reasoning Capability in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009210)] | — |
| 2026 | ICLR | **Vision-SR1: Self-Rewarding Vision-Language Model via Reasoning Decomposition and Multi-Reward Policy Optimization** | [[paper](https://iclr.cc/virtual/2026/poster/10010894)] | — |
| 2026 | NeurIPS | **Visual Latents Know More Than They Say: Unsilencing Latent Reasoning in MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/152643)] | — |
| 2026 | ICLR | **VisuRiddles: Fine-grained Perception is a Primary Bottleneck for Multimodal Large Language Models in Abstract Visual Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10008251)] | — |
| 2026 | ECCV | **VisWordBench: Bridging the Gap in Cross-modal Reasoning for Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4506)] | — |
| 2026 | EMNLP | **VITAL: Visual-Semantic Dual Supervision for Enhanced and Interpretable Latent Reasoning in Medical MLLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.97/)] | — |
| 2026 | ICLR | **VLM-SubtleBench: How Far Are VLMs from Human-Level Subtle Comparative Reasoning?** | [[paper](https://iclr.cc/virtual/2026/poster/10007352)] | — |
| 2026 | ICLR | **VTool-R1: VLMs Learn to Think with Images via Reinforcement Learning on Multimodal Tool Use** | [[paper](https://iclr.cc/virtual/2026/poster/10010280)] | — |
| 2026 | NeurIPS | **What MLLMs Learn about When they Learn about Multimodal Reasoning** | [[paper](https://neurips.cc/virtual/2026/poster/154858)] | — |
| 2026 | ICML | **What You Think is What You See: Driving Exploration in VLM Agents via Visual-Linguistic Curiosity** | [[paper](https://proceedings.mlr.press/v306/li26bj.html)] | — |
| 2026 | ACL | **When Seeing Is not Enough: Revealing the Limits of Active Reasoning in MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.1264/)] | — |
| 2026 | EMNLP | **Where Do Vision-Language Models Fail on Abstract Reasoning? An Information Processing Analysis of ARC** | [[paper](https://aclanthology.org/2026.emnlp-main.2595/)] | — |
| 2026 | ICLR | **Why Reinforcement Fine-Tuning Enables MLLMs Preserve Prior Knowledge Better: A Data Perspective** | [[paper](https://iclr.cc/virtual/2026/poster/10006983)] | — |
| 2026 | ACL | **WikiSeeker: Rethinking the Role of Vision-Language Models in Knowledge-Based Visual Question Answering** | [[paper](https://aclanthology.org/2026.findings-acl.268/)] | — |
| 2025 | NeurIPS | **ACT as Human: Multimodal Large Language Model Data Annotation with Critical Thinking** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/22bbfc36cb32d0baf7cd1c832da6f5e9-Abstract-Conference.html)] | — |
| 2025 | ACL | **AdamMeme: Adaptively Probe the Reasoning Capacity of Multimodal Large Language Models on Harmfulness** | [[paper](https://aclanthology.org/2025.acl-long.213/)] | — |
| 2025 | EMNLP | **AgentThink: A Unified Framework for Tool-Augmented Chain-of-Thought Reasoning in Vision-Language Models for Autonomous Driving** | [[paper](https://aclanthology.org/2025.findings-emnlp.564/)] | — |
| 2025 | ICLR | **AHA: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation** | [[paper](https://iclr.cc/virtual/2025/poster/30106)] | — |
| 2025 | CVPR | **Bayesian Test-Time Adaptation for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_Bayesian_Test-Time_Adaptation_for_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Boosting Multi-modal Keyphrase Prediction with Dynamic Chain-of-Thought in Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.798/)] | — |
| 2025 | EMNLP | **Cache-of-Thought: Master-Apprentice Framework for Cost-Effective Vision Language Model Reasoning** | [[paper](https://aclanthology.org/2025.emnlp-main.97/)] | — |
| 2025 | NeurIPS | **Can MLLMs Absorb Math Reasoning Abilities from LLMs as Free Lunch?** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bdcdf38389d7fcefc73c4c3720217155-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Caption This, Reason That: VLMs Caught in the Middle** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/39137b5a573126103c8812dcdb9d0187-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Chiron-o1: Igniting Multimodal Large Language Models towards Generalizable Medical Reasoning via Mentor-Intern Collaborative Search** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/967017dbe801dc95f5a2587c6d6a1ef3-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **COCO-Tree: Compositional Hierarchical Concept Trees for Enhanced Reasoning in Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.135/)] | — |
| 2025 | ICLR | **CogCoM: A Visual Language Model with Chain-of-Manipulations Reasoning** | [[paper](https://iclr.cc/virtual/2025/poster/30334)] | — |
| 2025 | ICCV | **Controlling Multimodal LLMs via Reward-guided Decoding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Manas_Controlling_Multimodal_LLMs_via_Reward-guided_Decoding_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Corvid: Improving Multimodal Large Language Models Towards Chain-of-Thought Reasoning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_Corvid_Improving_Multimodal_Large_Language_Models_Towards_Chain-of-Thought_Reasoning_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Critic-V: VLM Critics Help Catch VLM Errors in Multimodal Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Critic-V_VLM_Critics_Help_Catch_VLM_Errors_in_Multimodal_Reasoning_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Curr-ReFT: Overcoming Training Bottlenecks in Small-scale Vision-Language Models via Curriculum Reinforcement Finetuning** | [[paper](https://aclanthology.org/2025.findings-emnlp.643/)] | — |
| 2025 | NeurIPS | **CURV: Coherent Uncertainty-Aware Reasoning in Vision-Language Models for X-Ray Report Generation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/86a99b74adac7c77998902371f53850d-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Debating for Better Reasoning in Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.853/)] | — |
| 2025 | ICCV | **DocThinker: Explainable Multimodal Large Language Models with Rule-based Reinforcement Learning for Document Understanding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_DocThinker_Explainable_Multimodal_Large_Language_Models_with_Rule-based_Reinforcement_Learning_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **DOTA: Distributional Test-time Adaptation of Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d24189d251aa453b6d2eb3421ec48bcc-Abstract-Conference.html)] | — |
| 2025 | ICML | **ELEMENTAL: Interactive Learning from Demonstrations and Vision-Language Models for Reward Design in Robotics** | [[paper](https://proceedings.mlr.press/v267/chen25at.html)] | — |
| 2025 | ICML | **Enhancing Rating-Based Reinforcement Learning to Effectively Leverage Feedback from Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/luu25a.html)] | — |
| 2025 | NeurIPS | **Enhancing the Outcome Reward-based RL Training of MLLMs with Self-Consistency Sampling** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/befcd01725459b183bfa92058315c379-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **FairCoT: Enhancing Fairness in Text-to-Image Generation via Chain of Thought Reasoning with Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.42/)] | — |
| 2025 | NeurIPS | **First SFT, Second RL, Third UPT: Continual Improving Multi-Modal LLM Reasoning via Unsupervised Post-Training** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/59ddfff7979b43f54690fa986c0e5138-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **FlexAC: Towards Flexible Control of Associative Reasoning in Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/03b739d807a9c22a78ff3097558f68cf-Abstract-Conference.html)] | — |
| 2025 | ACL | **From Perception to Reasoning: Enhancing Vision-Language Models for Mobile UI Understanding** | [[paper](https://aclanthology.org/2025.findings-acl.1295/)] | — |
| 2025 | ICML | **Generalizing from SIMPLE to HARD Visual Reasoning: Can We Mitigate Modality Imbalance in VLMs?** | [[paper](https://proceedings.mlr.press/v267/park25j.html)] | — |
| 2025 | CVPR | **GFlowVLM: Enhancing Multi-step Reasoning in Vision-Language Models with Generative Flow Networks** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Kang_GFlowVLM_Enhancing_Multi-step_Reasoning_in_Vision-Language_Models_with_Generative_Flow_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **GoT: Unleashing Reasoning Capability of MLLM for Visual Generation and Editing** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61960fdfda4d4e95fa1c1f6e64bfe8bc-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **GRIT: Teaching MLLMs to Think with Images** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a92ee7e49a25412add0883454da6bed9-Abstract-Conference.html)] | — |
| 2025 | ICCV | **GTR: Guided Thought Reinforcement Prevents Thought Collapse in RL-based VLM Agent Training** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wei_GTR_Guided_Thought_Reinforcement_Prevents_Thought_Collapse_in_RL-based_VLM_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **GuardReasoner-VL: Safeguarding VLMs via Reinforced Reasoning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2a02b560822d564119fe3ac3be024ac6-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Hidden in Plain Sight: Reasoning in Underspecified and Misspecified Scenarios for Multimodal LLMs** | [[paper](https://aclanthology.org/2025.emnlp-main.1255/)] | — |
| 2025 | ICCV | **How Do Multimodal Large Language Models Handle Complex Multimodal Reasoning? Placing Them in An Extensible Escape Game** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_How_Do_Multimodal_Large_Language_Models_Handle_Complex_Multimodal_Reasoning_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **HSCR: Hierarchical Self-Contrastive Rewarding for Aligning Medical Vision Language Models** | [[paper](https://aclanthology.org/2025.acl-long.679/)] | — |
| 2025 | ACL | **Improve Vision Language Model Chain-of-thought Reasoning** | [[paper](https://aclanthology.org/2025.acl-long.82/)] | — |
| 2025 | ICLR | **Inference Optimal VLMs Need Fewer Visual Tokens and More Parameters** | [[paper](https://iclr.cc/virtual/2025/poster/30880)] | — |
| 2025 | CVPR | **Insight-V: Exploring Long-Chain Visual Reasoning with Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Dong_Insight-V_Exploring_Long-Chain_Visual_Reasoning_with_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Jigsaw-Puzzles: From Seeing to Understanding to Reasoning in Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1320/)] | — |
| 2025 | ICCV | **Latte: Collaborative Test-Time Adaptation of Vision-Language Models in Federated Learning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Bao_Latte_Collaborative_Test-Time_Adaptation_of_Vision-Language_Models_in_Federated_Learning_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Learning to Inference Adaptively for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xu_Learning_to_Inference_Adaptively_for_Multimodal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Lifting the Veil on Visual Information Flow in MLLMs: Unlocking Pathways to Faster Inference** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yin_Lifting_the_Veil_on_Visual_Information_Flow_in_MLLMs_Unlocking_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **LIRA: Reasoning Reconstruction via Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_LIRA_Reasoning_Reconstruction_via_Multimodal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **LLaVA-CoT: Let Vision Language Models Reason Step-by-Step** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xu_LLaVA-CoT_Let_Vision_Language_Models_Reason_Step-by-Step_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **LOMIA: Label-Only Membership Inference Attacks against Pre-trained Large Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e1de63ec74f40d3234c4e053f3528e18-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Look Again, Think Slowly: Enhancing Visual Reflection in Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.470/)] | — |
| 2025 | NeurIPS | **MindOmni: Unleashing Reasoning Generation in Vision Language Models with RGPO** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/802e90325f4c8546e13e5763b2ecab88-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Mint: A Simple Test-Time Adaptation of Vision-Language Models against Common Corruptions** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/54df19dc823e2cacff6d26640bac6c10-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Mulberry: Empowering MLLM with o1-like Reasoning and Reflection via Collective Monte Carlo Tree Search** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2b0c4fc1bd52329279c51ad2ddec9ace-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Multi-Cache Enhanced Prototype Learning for Test-Time Generalization of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Multi-Cache_Enhanced_Prototype_Learning_for_Test-Time_Generalization_of_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Multimodal Large Language Models for Inverse Molecular Design with Retrosynthetic Planning** | [[paper](https://iclr.cc/virtual/2025/poster/28198)] | — |
| 2025 | ICCV | **Multimodal LLMs as Customized Reward Models for Text-to-Image Generation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_Multimodal_LLMs_as_Customized_Reward_Models_for_Text-to-Image_Generation_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Natural Language Inference Improves Compositionality in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30305)] | — |
| 2025 | NeurIPS | **NaViL: Rethinking Scaling Properties of Native Multimodal Large Language Models under Data Constraints** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7b99e3c648898b9e4923dea0aeb4afa1-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Noisy Test-Time Adaptation in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28661)] | — |
| 2025 | CVPR | **Notes-guided MLLM Reasoning: Enhancing MLLM with Knowledge and Visual Notes for Visual Question Answering** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Fang_Notes-guided_MLLM_Reasoning_Enhancing_MLLM_with_Knowledge_and_Visual_Notes_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **On the Fine-Grained Planning Abilities of VLM Web Agents** | [[paper](https://aclanthology.org/2025.findings-emnlp.1382/)] | — |
| 2025 | NeurIPS | **OOD-Barrier: Build a Middle-Barrier for Open-Set Single-Image Test Time Adaptation via Vision Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dd391150be8cec625434323f6b1f9d14-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **PathoHR: Hierarchical Reasoning for Vision-Language Models in Pathology** | [[paper](https://aclanthology.org/2025.findings-emnlp.124/)] | — |
| 2025 | ICCV | **Perspective-Aware Reasoning in Vision-Language Models via Mental Imagery Simulation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Lee_Perspective-Aware_Reasoning_in_Vision-Language_Models_via_Mental_Imagery_Simulation_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Phi: Preference Hijacking in Multi-modal Large Language Models at Inference Time** | [[paper](https://aclanthology.org/2025.emnlp-main.901/)] | — |
| 2025 | NeurIPS | **PhysVLM-AVR: Active Visual Reasoning for Multimodal Large Language Models in Physical Environments** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/05e76d29b99b14f1c63fce1a93b4d4ec-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **R1-ShareVL: Incentivizing Reasoning Capabilities of Multimodal Large Language Models via Share-GRPO** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/73b75e4eafbdb617822bba262cc81c76-Abstract-Conference.html)] | — |
| 2025 | ICCV | **R1-VL: Learning to Reason with Multimodal Large Language Models via Step-wise Group Relative Policy Optimization** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_R1-VL_Learning_to_Reason_with_Multimodal_Large_Language_Models_via_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **RA-TTA: Retrieval-Augmented Test-Time Adaptation for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/29434)] | — |
| 2025 | ICML | **Re-ranking Reasoning Context with Tree Search Makes Large Vision-Language Models Stronger** | [[paper](https://proceedings.mlr.press/v267/yang25at.html)] | — |
| 2025 | CVPR | **Realistic Test-Time Adaptation of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zanella_Realistic_Test-Time_Adaptation_of_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Reason-RFT: Reinforcement Fine-Tuning for Visual Reasoning of Vision Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/08d70284b013c03ba89cd2b642bc864b-Abstract-Conference.html)] | — |
| 2025 | ICML | **Reasoning Limitations of Multimodal Large Language Models. A case study of Bongard Problems** | [[paper](https://proceedings.mlr.press/v267/malkinski25a.html)] | — |
| 2025 | CVPR | **Rethinking Few-Shot Adaptation of Vision-Language Models in Two Stages** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Farina_Rethinking_Few-Shot_Adaptation_of_Vision-Language_Models_in_Two_Stages_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Rethinking Vision-Language Model in Face Forensics: Multi-Modal Interpretable Forged Face Detector** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Rethinking_Vision-Language_Model_in_Face_Forensics_Multi-Modal_Interpretable_Forged_Face_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **RetroInText: A Multimodal Large Language Model Enhanced Framework for Retrosynthetic Planning via In-Context Representation Learning** | [[paper](https://iclr.cc/virtual/2025/poster/30129)] | — |
| 2025 | ACL | **Self-Rewarding Large Vision-Language Models for Optimizing Prompts in Text-to-Image Generation** | [[paper](https://aclanthology.org/2025.findings-acl.383/)] | — |
| 2025 | EMNLP | **SemVink: Advancing VLMs’ Semantic Understanding of Optical Illusions via Visual Global Thinking** | [[paper](https://aclanthology.org/2025.emnlp-main.1381/)] | — |
| 2025 | NeurIPS | **Sherlock: Self-Correcting Reasoning in Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/93397b489222f1e66a862f795fc32b96-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **SRPO: Enhancing Multimodal LLM Reasoning via Reflection-Aware Reinforcement Learning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e1d40e928125c515099a3fdb75f06a50-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Statistics Caching Test-Time Adaptation for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/09eadc995e2a0293f1bc622a3e68fb18-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Taming the Untamed: Graph-Based Knowledge Retrieval and Reasoning for MLLMs to Conquer the Unknown** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Taming_the_Untamed_Graph-Based_Knowledge_Retrieval_and_Reasoning_for_MLLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Test-Time Retrieval-Augmented Adaptation for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Fan_Test-Time_Retrieval-Augmented_Adaptation_for_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Test-Time Spectrum-Aware Latent Steering for Zero-Shot Generalization in Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ddf43af256e11499149cf06040c62caa-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Think or Not? Selective Reasoning via Reinforcement Learning for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a168b27492ec2eb7aa184815fa0cd046-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Thinking_in_Space_How_Multimodal_Large_Language_Models_See_Remember_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **ThinkSound: Chain-of-Thought Reasoning in Multimodal LLMs for Audio Generation and Editing** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/710f3f8473b93394505a082f9a8f3ba2-Abstract-Conference.html)] | — |
| 2025 | ICLR | **TLDR: Token-Level Detective Reward Model for Large Vision Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/29193)] | — |
| 2025 | ACL | **Training Multi-Modal LLMs through Dialogue Planning for HRI** | [[paper](https://aclanthology.org/2025.findings-acl.837/)] | — |
| 2025 | NeurIPS | **Training-Free Test-Time Adaptation via Shape and Style Guidance for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e07ad202df8672e3cf9d0203d86f5a55-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Unified Reinforcement and Imitation Learning for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e58497367bc8730f61a87d37800c0a06-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Unveiling Chain of Step Reasoning for Vision-Language Models with Fine-grained Rewards** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a68120d2eb2f53f7d9e71547591aef11-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **VAGEN: Reinforcing World Model Reasoning for Multi-Turn VLM Agents** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fc6688d75adde86b9df910769c1d02e3-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **ViCrit: A Verifiable Reinforcement Learning Proxy Task for Visual Perception in VLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/545f4b500fc99ccc4424b50efa959b30-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **VL-Rethinker: Incentivizing Self-Reflection of Vision-Language Models with Reinforcement Learning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2c84844a559e4f962752570bff456ae4-Abstract-Conference.html)] | — |
| 2025 | ICCV | **VLR-Driver: Large Vision-Language-Reasoning Models for Embodied Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Kong_VLR-Driver_Large_Vision-Language-Reasoning_Models_for_Embodied_Autonomous_Driving_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **VReST: Enhancing Reasoning in Large Vision-Language Models through Tree Search and Self-Reward Mechanism** | [[paper](https://aclanthology.org/2025.acl-long.199/)] | — |
| 2025 | NeurIPS | **World-aware Planning Narratives Enhance Large Vision-Language Model Planner** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/48992045205729796194da77690a4547-Abstract-Conference.html)] | — |
| 2024 | EMNLP | **Are Large Vision Language Models up to the Challenge of Chart Comprehension and Reasoning** | [[paper](https://aclanthology.org/2024.findings-emnlp.191/)] | — |
| 2024 | EMNLP | **Math-LLaVA: Bootstrapping Mathematical Reasoning for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.268/)] | — |
| 2024 | ECCV | **NavGPT-2: Unleashing Navigational Reasoning Capability for Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/745)] | — |
| 2024 | ECCV | **Reinforcement Learning Friendly Vision-Language Model for Minecraft** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1845)] | — |

### Efficient VLMs and Deployment
_(191 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | ECCV | **Accelerating Multimodal Large Language Models with Prior-Corrected Token Reduction** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3636)] | — |
| 2026 | EMNLP | **Ada-DeVL: Adaptive Decoupling of Visual and Logical Reasoning Pathways for Efficient MLLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.417/)] | — |
| 2026 | CVPR | **AdaptVision: Efficient Vision-Language Models via Adaptive Visual Acquisition** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_AdaptVision_Efficient_Vision-Language_Models_via_Adaptive_Visual_Acquisition_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **AgilePruner: An Empirical Study of Attention and Diversity for Adaptive Visual Token Pruning in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011749)] | — |
| 2026 | CVPR | **ApET: Approximation-Error Guided Token Compression for Efficient VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ma_ApET_Approximation-Error_Guided_Token_Compression_for_Efficient_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Ask Less, See More: Communication-Conditioned Token Pruning for Vehicle-to-Vehicle Cooperative Autonomous Driving with Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/sun26y.html)] | — |
| 2026 | CVPR | **Attention-aware Inference Optimizations for Large Vision-Language Models with Memory-efficient Decoding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ilhan_Attention-aware_Inference_Optimizations_for_Large_Vision-Language_Models_with_Memory-efficient_Decoding_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Beyond Next-Token Alignment: Distilling Multimodal Large Language Models via Token Interactions** | [[paper](https://proceedings.mlr.press/v306/chen26gr.html)] | — |
| 2026 | NeurIPS | **Breaking Modality Heterogeneity in Low-Bit Quantization for Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153382)] [[code](https://github.com/EMVision-NK/SplitQ)] | — |
| 2026 | ACL | **CAPA: Contribution-Aware Pruning and FFN Approximation for Efficient Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1371/)] | — |
| 2026 | ICLR | **Catching the Details: Self-Distilled RoI Predictors for Fine-Grained MLLM Perception** | [[paper](https://iclr.cc/virtual/2026/poster/10010825)] | — |
| 2026 | NeurIPS | **Comp$^2$VLM: A Hybrid Framework Combining Quantization and Lossless Compression for Efficient Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153373)] | — |
| 2026 | ICLR | **CompoDistill: Attention Distillation for Compositional Reasoning in Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10009041)] | — |
| 2026 | ACL | **CrisPrune: Combining Contextual Relevance and Intrinsic Saliency for Efficient Visual Token Pruning in MLLMs** | [[paper](https://aclanthology.org/2026.findings-acl.663/)] | — |
| 2026 | ECCV | **CURE: Cumulative Knowledge Reuse for Efficient Device-Server Hybrid Inference in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5036)] | — |
| 2026 | ACL | **DANCE: Diversity-attended Dynamic Caching with Asymmetric Quantization for Test-time Adaptation of Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1860/)] | — |
| 2026 | ACL | **Distilling the Essence, Discarding the Dross: Improving Fairness in Multimodal Large Language Models via Historical Reflection-Guided Prompt Optimization** | [[paper](https://aclanthology.org/2026.findings-acl.1459/)] | — |
| 2026 | ACL | **DRIFT: Transferring Reasoning Priors for Efficient MLLM Fine-Tuning** | [[paper](https://aclanthology.org/2026.findings-acl.1015/)] | — |
| 2026 | NeurIPS | **DRScaffold: Boosting Dense-Scene Reasoning in Lightweight Vision Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/150625)] | — |
| 2026 | CVPR | **DUET-VLM: Dual stage Unified Efficient Token reduction for VLM Training and Inference** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Singh_DUET-VLM_Dual_stage_Unified_Efficient_Token_reduction_for_VLM_Training_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Efficient Distributed MLLM Training with Cornstarch** | [[paper](https://proceedings.mlr.press/v306/jang26g.html)] | — |
| 2026 | ACL | **Efficient Inference for Large Vision-Language Models: Bottlenecks, Techniques, and Prospects** | [[paper](https://aclanthology.org/2026.findings-acl.1057/)] | — |
| 2026 | ICLR | **Efficient Test-Time Scaling for Small Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007164)] | — |
| 2026 | ICLR | **ERGO: Efficient High-Resolution Visual Understanding for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008298)] | — |
| 2026 | ICLR | **EventFlash: Towards Efficient MLLMs for Event-Based Vision** | [[paper](https://iclr.cc/virtual/2026/poster/10009544)] | — |
| 2026 | CVPR | **EvoComp: Learning Visual Token Compression for Multimodal Large Language Models via Semantic-Guided Evolutionary Labeling** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Song_EvoComp_Learning_Visual_Token_Compression_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **FairLLaVA: Fairness-Aware Parameter-Efficient Fine-Tuning for Large Vision-Language Assistants** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bhosale_FairLLaVA_Fairness-Aware_Parameter-Efficient_Fine-Tuning_for_Large_Vision-Language_Assistants_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Fewer Tokens, Fewer Layers: Efficient Vision Token Pruning and On-Policy Distillation to Accelerate VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/152441)] | — |
| 2026 | CVPR | **Fine-Grained Post-Training Quantization for Large Vision Language Models with Quantization-Aware Integrated Gradients** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiang_Fine-Grained_Post-Training_Quantization_for_Large_Vision_Language_Models_with_Quantization-Aware_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **For-Value: Efficient Forward-Only Data Valuation for finetuning LLMs and VLMs** | [[paper](https://aclanthology.org/2026.acl-long.664/)] | — |
| 2026 | ECCV | **Fourier Compressor: Frequency-Domain Visual Token Compression for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3240)] | — |
| 2026 | ACL | **From Inheritance to Saturation: Disentangling the Evolution of Visual Redundancy for Architecture-Aware MLLM Inference Acceleration** | [[paper](https://aclanthology.org/2026.acl-long.787/)] | — |
| 2026 | EMNLP | **From Saliency to Discriminability: Rank-Preserving Visual Token Pruning for VLM Rerankers** | [[paper](https://aclanthology.org/2026.emnlp-main.1936/)] | — |
| 2026 | ICML | **Gated Relational Alignment via Confidence-based Distillation for Efficient VLMs** | [[paper](https://proceedings.mlr.press/v306/chen26am.html)] | — |
| 2026 | NeurIPS | **HEED: Density-Weighted Residual Alignment for Hybrid Vision-Language Model Distillation** | [[paper](https://neurips.cc/virtual/2026/poster/150667)] [[code](https://github.com/jha-lab/HEED)] | — |
| 2026 | NeurIPS | **Hide to See: Reasoning-prefix Masking for Visual-anchored Thinking in VLM Distillation** | [[paper](https://neurips.cc/virtual/2026/poster/149574)] | — |
| 2026 | ICLR | **HiDrop: Hierarchical Vision Token Reduction in MLLMs via Late Injection, Concave Pyramid Pruning, and Early Exit** | [[paper](https://iclr.cc/virtual/2026/poster/10011723)] | — |
| 2026 | ACL | **HiPrune: Hierarchical Attention for Efficient Token Pruning in Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.162/)] | — |
| 2026 | ECCV | **HSD: Training-Free Acceleration for Document Parsing Vision-Language Models with Hierarchical Speculative Decoding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5282)] | — |
| 2026 | CVPR | **Hybrid Token Compression for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Hybrid_Token_Compression_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **HybridKV: Hybrid KV Cache Compression for Efficient Multimodal Large Language Model Inference** | [[paper](https://aclanthology.org/2026.acl-long.594/)] | — |
| 2026 | CVPR | **IF-Prune: Information-Flow Guided Token Pruning for Efficient Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_IF-Prune_Information-Flow_Guided_Token_Pruning_for_Efficient_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **ImpQuant: Fine-Grained Importance-Aware Quantization for Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zhou26c.html)] | — |
| 2026 | ICML | **Improving Visual Token Reduction via Rectifying Distortions for Efficient Multimodal LLM Inference** | [[paper](https://proceedings.mlr.press/v306/cho26b.html)] | — |
| 2026 | ICLR | **LearnPruner: Rethinking Attention-based Token Pruning in Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010731)] | — |
| 2026 | CVPR | **LOREAL: Mitigating Low-Resolution Challenges in Vision-Language Models with Attribute-driven Prompt Self-Distillation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_LOREAL_Mitigating_Low-Resolution_Challenges_in_Vision-Language_Models_with_Attribute-driven_Prompt_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **LSVD: Loss-Aware Low-Rank Approximation for Efficient Low-Precision Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153335)] [[code](https://github.com/SAI-Lab-NYU/LSVD)] | — |
| 2026 | ECCV | **Magic-MM-Embedding: Towards Visual-Token-Efficient Universal Multimodal Embedding with MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5057)] | — |
| 2026 | CVPR | **Masking Teacher and Reinforcing Student for Distilling Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Masking_Teacher_and_Reinforcing_Student_for_Distilling_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **MASQuant: Modality-Aware Smoothing Quantization for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_MASQuant_Modality-Aware_Smoothing_Quantization_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **MCTQ: Modality-Coordinated Transformation Quantization for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1997/)] | — |
| 2026 | CVPR | **MiniCPM-V 4.5: Cooking Efficient MLLMs via Architecture, Data, and Training Recipe** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yu_MiniCPM-V_4.5_Cooking_Efficient_MLLMs_via_Architecture_Data_and_Training_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **MMTok: Multimodal Coverage Maximization for Efficient Inference of VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010447)] | — |
| 2026 | EMNLP | **MODE: Modality-Decomposed Expert-Level Mixed-Precision Quantization for MoE Multimodal LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.910/)] | — |
| 2026 | CVPR | **MoDES: Accelerating Mixture-of-Experts Multimodal Large Language Models via Dynamic Expert Skipping** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_MoDES_Accelerating_Mixture-of-Experts_Multimodal_Large_Language_Models_via_Dynamic_Expert_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **MVP: Multi-View-Guided Token Pruning for Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2066/)] | — |
| 2026 | ECCV | **MVPruner: Dynamic Token Pruning for Accelerating Multi-view Vision-Language Models in Autonomous Driving** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5547)] | — |
| 2026 | ECCV | **NaVLM-PVC: Progressive Visual Compression for Efficient Native-Resolution Encoding in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4176)] | — |
| 2026 | NeurIPS | **OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/151867)] | — |
| 2026 | NeurIPS | **PACE: Pareto-Adaptive Compression for Efficient Native MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/148537)] | — |
| 2026 | CVPR | **Parameter-Efficient Adaptation for MLLMs via Implicit Modality Decomposition** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Parameter-Efficient_Adaptation_for_MLLMs_via_Implicit_Modality_Decomposition_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Photon: Speedup Volume Understanding with Efficient Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006614)] | — |
| 2026 | ICLR | **PPE: Positional Preservation Embedding for Token Compression in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009775)] | — |
| 2026 | ACL | **Preserving Language Capabilities in Vision-Language Models via Representation Regulation** | [[paper](https://aclanthology.org/2026.findings-acl.1210/)] | — |
| 2026 | NeurIPS | **PRISM: Spectral Pruning and Reconstruction for Parameter-Efficient Model Merging of MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/149785)] [[code](https://github.com/ShiWuxuan/PRISM)] | — |
| 2026 | NeurIPS | **ProQuant: Progressive Quantization-aware Training for Edge MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/148767)] | — |
| 2026 | ICLR | **Prune Redundancy, Preserve Essence: Vision Token Compression in VLMs via Synergistic Importance-Diversity** | [[paper](https://iclr.cc/virtual/2026/poster/10008000)] | — |
| 2026 | CVPR | **Prune2Drive: A Plug-and-Play Framework for Accelerating Vision-Language Models in Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiong_Prune2Drive_A_Plug-and-Play_Framework_for_Accelerating_Vision-Language_Models_in_Autonomous_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **QuietPrune: Query-Guided Early Token Pruning for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Gao_QuietPrune_Query-Guided_Early_Token_Pruning_for_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Rethinking Token Reduction for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Rethinking_Token_Reduction_for_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Scaling Large Vision-Language Model RL Training via Efficient Load Balancing** | [[paper](https://iclr.cc/virtual/2026/poster/10008689)] | — |
| 2026 | CVPR | **SCoRe: Salience-Coverage Reduction for Vision Token Pruning in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SCoRe_Salience-Coverage_Reduction_for_Vision_Token_Pruning_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **SearchV: Evolutionary Fine-Grained Visual-Token Skipping for Efficient Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/150488)] | — |
| 2026 | ICLR | **Shuffle-R1: Efficient RL framework for Multimodal Large Language Models via Data-centric Dynamic Shuffle** | [[paper](https://iclr.cc/virtual/2026/poster/10007559)] | — |
| 2026 | EMNLP | **SieveServe: Adaptive Visual Token Pruning for Reliable and Efficient Multimodal LLM Inference** | [[paper](https://aclanthology.org/2026.emnlp-main.648/)] | — |
| 2026 | NeurIPS | **Simple yet Effective Semi-supervised Knowledge Distillation from Vision-Language Models via Dual-Head Optimization** | [[paper](https://neurips.cc/virtual/2026/poster/151357)] | — |
| 2026 | ECCV | **SpecEyes: Accelerating Agentic Multimodal LLM via Speculative Planning and Perception** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3726)] | — |
| 2026 | NeurIPS | **SPHQuant: Efficient Extreme Low Bit Weight Quantization for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/150740)] | — |
| 2026 | ECCV | **Stabilizing Ultra-Low-Bit Quantization of Multimodal LLMs via Global Bit Allocation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5767)] | — |
| 2026 | ECCV | **Structured Redundancy Modeling for Efficient Visual Token Pruning in High-Resolution MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5909)] | — |
| 2026 | NeurIPS | **SwiftVLM: Efficient Vision-Language Model Inference via Cross-Layer Token Bypass** | [[paper](https://neurips.cc/virtual/2026/poster/150961)] | — |
| 2026 | ICLR | **Task-Related Token Compression in Multimodal Large Language Models from an Explainability Perspective** | [[paper](https://iclr.cc/virtual/2026/poster/10008889)] | — |
| 2026 | ACL | **TinyAlign: Boosting Lightweight Vision-Language Models by Mitigating Modal Alignment Bottlenecks** | [[paper](https://aclanthology.org/2026.findings-acl.223/)] | — |
| 2026 | ECCV | **Token-level Response-visual Attention Guidance for Multimodal LLMs Knowledge Distillation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5853)] | — |
| 2026 | CVPR | **TransPrune: Token Transition Pruning for Efficient Large Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_TransPrune_Token_Transition_Pruning_for_Efficient_Large_Vision-Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **TwinPrune: Density-Aware Two-Phase Token Pruning for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/151130)] | — |
| 2026 | ICML | **UHR-BAT: Budget-Aware Token Compression Vision-Language model for Ultra-High-Resolution Remote Sensing** | [[paper](https://proceedings.mlr.press/v306/dang26a.html)] | — |
| 2026 | CVPR | **Uncertainty-Aware Knowledge Distillation for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Uncertainty-Aware_Knowledge_Distillation_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **VEQ: Modality-Adaptive Quantization for MoE Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/qin26d.html)] | — |
| 2026 | NeurIPS | **Vision-OPD: Learning to See Fine Details for Multimodal LLMs via On-Policy Self-Distillation** | [[paper](https://neurips.cc/virtual/2026/poster/151295)] [[code](https://github.com/VisionOPD/Vision-OPD)] | — |
| 2026 | ICLR | **VisionTrim: Unified Vision Token Compression for Training-Free MLLM Acceleration** | [[paper](https://iclr.cc/virtual/2026/poster/10011500)] | — |
| 2026 | ACL | **VisPCO: Visual Token Pruning Configuration Optimization via Budget-Aware Pareto-Frontier Learning for Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.420/)] | — |
| 2026 | NeurIPS | **Visual-Advantage On-Policy Distillation for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149701)] [[code](https://github.com/handsome-rich/VA-OPD)] | — |
| 2026 | CVPR | **VLM-PTQ: Efficient Post-Training Quantization for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_VLM-PTQ_Efficient_Post-Training_Quantization_for_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **VOLD: Reasoning Transfer from LLMs to Vision-Language Models via On-Policy Distillation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bousselham_VOLD_Reasoning_Transfer_from_LLMs_to_Vision-Language_Models_via_On-Policy_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **What "Not" to Detect: Negation-Aware VLMs via Structured Reasoning and Token Merging** | [[paper](https://iclr.cc/virtual/2026/poster/10008077)] | — |
| 2026 | ECCV | **Why and When Visual Token Pruning Fails? A Study on Relevant Visual Information Shift in MLLMs Decoding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5552)] | — |
| 2026 | ICLR | **WSVD: Weighted Low-Rank Approximation for Fast and Efficient Execution of Low-Precision Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006413)] | — |
| 2025 | ACL | **A Parameter-Efficient and Fine-Grained Prompt Learning for Vision-Language Models** | [[paper](https://aclanthology.org/2025.acl-long.1514/)] | — |
| 2025 | CVPR | **A Stitch in Time Saves Nine: Small VLM is a Precise Guidance for Accelerating Large VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_A_Stitch_in_Time_Saves_Nine_Small_VLM_is_a_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Accelerating Multimodal Large Language Models by Searching Optimal Vision Token Reduction** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_Accelerating_Multimodal_Large_Language_Models_by_Searching_Optimal_Vision_Token_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Accelerating Multimodal Large Language Models via Dynamic Visual-Token Exit and the Empirical Findings** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f60d4225745fb682bd088b63dcbbe52d-Abstract-Conference.html)] | — |
| 2025 | CVPR | **AdaDARE-gamma: Balancing Stability and Plasticity in Multi-modal LLMs through Efficient Adaptation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xie_AdaDARE-gamma_Balancing_Stability_and_Plasticity_in_Multi-modal_LLMs_through_Efficient_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **AdaMMS: Model Merging for Heterogeneous Multimodal Large Language Models with Unsupervised Coefficient Optimization** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Du_AdaMMS_Model_Merging_for_Heterogeneous_Multimodal_Large_Language_Models_with_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **AIM: Adaptive Inference of Multi-Modal LLMs via Token Merging and Pruning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhong_AIM_Adaptive_Inference_of_Multi-Modal_LLMs_via_Token_Merging_and_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **ATP-LLaVA: Adaptive Token Pruning for Large Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Ye_ATP-LLaVA_Adaptive_Token_Pruning_for_Large_Vision_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **BabyVLM: Data-Efficient Pretraining of VLMs Inspired by Infant Learning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_BabyVLM_Data-Efficient_Pretraining_of_VLMs_Inspired_by_Infant_Learning_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Balanced Token Pruning: Accelerating Vision Language Models Beyond Local Optimization** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5aab3631d0d3131281fb88265db69480-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Beyond Attention or Similarity: Maximizing Conditional Diversity for Token Pruning in MLLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2433fec2144ccf5fea1c9c5ebdbc3924-Abstract-Conference.html)] | — |
| 2025 | ICLR | **ColPali: Efficient Document Retrieval with Vision Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28336)] | — |
| 2025 | CVPR | **Conical Visual Concentration for Efficient Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xing_Conical_Visual_Concentration_for_Efficient_Large_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **CoreMatching: A Co-adaptive Sparse Inference Framework with Token and Neuron Pruning for Comprehensive Acceleration of Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/wang25eb.html)] | — |
| 2025 | EMNLP | **CoViPAL: Layer-wise Contextualized Visual Token Pruning for Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1127/)] | — |
| 2025 | EMNLP | **DCP: Dual-Cue Pruning for Efficient Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1074/)] | — |
| 2025 | EMNLP | **Distill Visual Chart Reasoning Ability from LLMs to MLLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.172/)] | — |
| 2025 | CVPR | **Distilling Multi-modal Large Language Models for Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hegde_Distilling_Multi-modal_Large_Language_Models_for_Autonomous_Driving_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **DocVLM: Make Your VLM an Efficient Reader** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Nacson_DocVLM_Make_Your_VLM_an_Efficient_Reader_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Does Acceleration Cause Hidden Instability in Vision Language Models? Uncovering Instance-Level Divergence Through a Large-Scale Empirical Study** | [[paper](https://aclanthology.org/2025.emnlp-main.425/)] | — |
| 2025 | ICML | **Double-Filter: Efficient Fine-tuning of Pre-trained Vision-Language Models via Patch&Layer Filtering** | [[paper](https://proceedings.mlr.press/v267/he25e.html)] | — |
| 2025 | NeurIPS | **DyMU: Dynamic Merging and Virtual Unmerging for Efficient Variable-Length VLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/69b7023c2d69e228bb308cb5d4c785f3-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Dynamic-LLaVA: Efficient Multimodal Large Language Models via Dynamic Vision-language Context Sparsification** | [[paper](https://iclr.cc/virtual/2025/poster/28727)] | — |
| 2025 | ICLR | **Efficient and Context-Aware Label Propagation for Zero-/Few-Shot Training-Free Adaptation of Vision-Language Model** | [[paper](https://iclr.cc/virtual/2025/poster/30482)] | — |
| 2025 | NeurIPS | **Efficient Multi-modal Large Language Models via Progressive Consistency Distillation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6518f9339196e172fa0ceef48a85543a-Abstract-Conference.html)] | — |
| 2025 | CVPR | **EfficientLLaVA: Generalizable Auto-Pruning for Large Vision-language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liang_EfficientLLaVA_Generalizable_Auto-Pruning_for_Large_Vision-language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **ElasticMM: Efficient Multimodal LLMs Serving with Elastic Multimodal Parallelism** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/87726969ce38e9a676ca1fd4459ba77d-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Elevating Visual Perception in Multimodal LLMs with Visual Embedding Distillation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/75ed738c083f8941cfc990245e4f6265-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Fast-Slow Thinking GRPO for Large Vision-Language Model Reasoning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fa9259a773e85c49624aea9de2ff9146-Abstract-Conference.html)] | — |
| 2025 | CVPR | **FastVLM: Efficient Vision Encoding for Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Vasu_FastVLM_Efficient_Vision_Encoding_for_Vision_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Feather the Throttle: Revisiting Visual Token Pruning for Vision-Language Model Acceleration** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Endo_Feather_the_Throttle_Revisiting_Visual_Token_Pruning_for_Vision-Language_Model_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **FlowCut: Rethinking Redundancy via Information Flow for Efficient Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/88441fee0c0dacceb95e4ad77ece5d0a-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **FOCUS: Internal MLLM Representations for Efficient Fine-Grained Visual Question Answering** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8b02cdb04bc6351d36565b5c874bb804-Abstract-Conference.html)] | — |
| 2025 | ICCV | **FOLDER: Accelerating Multi-Modal Large Language Models with Enhanced Performance** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_FOLDER_Accelerating_Multi-Modal_Large_Language_Models_with_Enhanced_Performance_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Glance2Gaze: Efficient Vision-Language Models from Glance Fusion to Gaze Compression** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/64ad7b36b497f375ded2e6f15713ed4c-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Growing a Twig to Accelerate Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Shao_Growing_a_Twig_to_Accelerate_Large_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Hawaii: Hierarchical Visual Knowledge Transfer for Efficient Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/018af723a54a6d3bc5706d3a3126abf0-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **HyperET: Efficient Training in Hyperbolic Space for Multi-modal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0bcd8d153b8c548629eca53f4ebdeb42-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Language-Specific Layer Matters: Efficient Multilingual Enhancement for Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.666/)] | — |
| 2025 | EMNLP | **LEO-MINI: An Efficient Multimodal Large Language Model using Conditional Token Reduction and Mixture of Multi-Modal Experts** | [[paper](https://aclanthology.org/2025.emnlp-main.368/)] | — |
| 2025 | ICCV | **LLaVA-KD: A Framework of Distilling Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Cai_LLaVA-KD_A_Framework_of_Distilling_Multimodal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **LongLLaVA: Scaling Multi-modal LLMs to 1000 Images Efficiently via a Hybrid Architecture** | [[paper](https://aclanthology.org/2025.findings-emnlp.1168/)] | — |
| 2025 | EMNLP | **Making VLMs More Robot-Friendly: Self-Critical Distillation of Low-Level Procedural Reasoning** | [[paper](https://aclanthology.org/2025.emnlp-main.1658/)] | — |
| 2025 | EMNLP | **MASSV: Multimodal Adaptation and Self-Data Distillation for Speculative Decoding of Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.656/)] | — |
| 2025 | ICCV | **MaTVLM: Hybrid Mamba-Transformer for Efficient Vision-Language Modeling** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_MaTVLM_Hybrid_Mamba-Transformer_for_Efficient_Vision-Language_Modeling_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **MBQ: Modality-Balanced Quantization for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_MBQ_Modality-Balanced_Quantization_for_Large_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **METEOR: Multi-Encoder Collaborative Token Pruning for Efficient Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_METEOR_Multi-Encoder_Collaborative_Token_Pruning_for_Efficient_Vision_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Mini-Monkey: Alleviating the Semantic Sawtooth Effect for Lightweight MLLMs via Complementary Image Pyramid** | [[paper](https://iclr.cc/virtual/2025/poster/30854)] | — |
| 2025 | ICML | **MMInference: Accelerating Pre-filling for Long-Context Visual Language Models via Modality-Aware Permutation Sparse Attention** | [[paper](https://proceedings.mlr.press/v267/li25aq.html)] | — |
| 2025 | CVPR | **MoVE-KD: Knowledge Distillation for VLMs with Mixture of Visual Encoders** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Cao_MoVE-KD_Knowledge_Distillation_for_VLMs_with_Mixture_of_Visual_Encoders_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Multi-modal Agent Tuning: Building a VLM-Driven Agent for Efficient Tool Usage** | [[paper](https://iclr.cc/virtual/2025/poster/31249)] | — |
| 2025 | EMNLP | **NLKI: A Lightweight Natural Language Knowledge Integration Framework for Improving Small VLMs in Commonsense VQA Tasks** | [[paper](https://aclanthology.org/2025.findings-emnlp.557/)] | — |
| 2025 | CVPR | **NVILA: Efficient Frontier Visual Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_NVILA_Efficient_Frontier_Visual_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **OmniBal: Towards Fast Instruction-Tuning for Vision-Language Models via Omniverse Computation Balance** | [[paper](https://proceedings.mlr.press/v267/yao25d.html)] | — |
| 2025 | EMNLP | **POINTS-Reader: Distillation-Free Adaptation of Vision-Language Models for Document Conversion** | [[paper](https://aclanthology.org/2025.emnlp-main.82/)] | — |
| 2025 | NeurIPS | **QSVD: Efficient Low-rank Approximation for Unified Query-Key-Value Weight Compression in Low-Precision Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/028ef7e68a5ea25fc26cd6abf3a5c147-Abstract-Conference.html)] | — |
| 2025 | ACL | **RedundancyLens: Revealing and Exploiting Visual Token Processing Redundancy for Efficient Decoder-Only MLLMs** | [[paper](https://aclanthology.org/2025.findings-acl.1233/)] | — |
| 2025 | NeurIPS | **Retrv-R1: A Reasoning-Driven MLLM Framework for Universal and Efficient Multimodal Retrieval** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fac28e6ecee78ddcaa938d10bc90cf50-Abstract-Conference.html)] | — |
| 2025 | ICCV | **ShortV: Efficient Multimodal Large Language Models by Freezing Visual Tokens in Ineffective Layers** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yuan_ShortV_Efficient_Multimodal_Large_Language_Models_by_Freezing_Visual_Tokens_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Skip Tuning: Pre-trained Vision-Language Models are Effective and Efficient Adapters Themselves** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Skip_Tuning_Pre-trained_Vision-Language_Models_are_Effective_and_Efficient_Adapters_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Skip-Vision: Efficient and Scalable Acceleration of Vision-Language Models via Adaptive Token Skipping** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zeng_Skip-Vision_Efficient_and_Scalable_Acceleration_of_Vision-Language_Models_via_Adaptive_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **SparseVILA: Decoupling Visual Sparsity for Efficient VLM Inference** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Khaki_SparseVILA_Decoupling_Visual_Sparsity_for_Efficient_VLM_Inference_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **SparseVLM: Visual Token Sparsification for Efficient Vision-Language Model Inference** | [[paper](https://proceedings.mlr.press/v267/zhang25s.html)] | — |
| 2025 | ICML | **Surrogate Prompt Learning: Towards Efficient and Diverse Prompt Learning for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/liu25bx.html)] | — |
| 2025 | ACL | **Token Pruning in Multimodal Large Language Models: Are We Solving the Right Problem?** | [[paper](https://aclanthology.org/2025.findings-acl.802/)] | — |
| 2025 | ICML | **Towards Efficient Online Tuning of VLM Agents via Counterfactual Soft Reinforcement Learning** | [[paper](https://proceedings.mlr.press/v267/feng25n.html)] | — |
| 2025 | NeurIPS | **VisionThink: Smart and Efficient Vision Language Model via Reinforcement Learning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/88be023075a5a3ff3dc3b5d26623fa22-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **VisiPruner: Decoding Discontinuous Cross-Modal Dynamics for Efficient Multimodal LLMs** | [[paper](https://aclanthology.org/2025.emnlp-main.955/)] | — |
| 2025 | NeurIPS | **ViSpec: Accelerating Vision-Language Models with Vision-Aware Speculative Decoding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a7bfdee9544cea324cf183ac03c7d5c0-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model** | [[paper](https://arxiv.org/abs/2505.03739)] [[code](https://github.com/VITA-MLLM/VITA-Audio)] | Nanjing University |
| 2025 | ICLR | **VL-Cache: Sparsity and Modality-Aware KV Cache Compression for Vision-Language Model Inference Acceleration** | [[paper](https://iclr.cc/virtual/2025/poster/30231)] | — |
| 2025 | CVPR | **VL2Lite: Task-Specific Knowledge Distillation from Large Vision-Language Models to Lightweight Networks** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Jang_VL2Lite_Task-Specific_Knowledge_Distillation_from_Large_Vision-Language_Models_to_Lightweight_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **VLM in a flash: I/O-Efficient Sparsification of Vision-Language Model via Neuron Chunking** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/29ba217edaef1492a7f648a29b656a55-Abstract-Conference.html)] | — |
| 2025 | CVPR | **VLMs-Guided Representation Distillation for Efficient Vision-Based Reinforcement Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xu_VLMs-Guided_Representation_Distillation_for_Efficient_Vision-Based_Reinforcement_Learning_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **When Big Models Train Small Ones: Label-Free Model Parity Alignment for Efficient Visual Question Answering using Small VLMs** | [[paper](https://aclanthology.org/2025.emnlp-main.1613/)] | — |
| 2025 | ICCV | **When Large Vision-Language Model Meets Large Remote Sensing Imagery: Coarse-to-Fine Text-Guided Token Pruning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Luo_When_Large_Vision-Language_Model_Meets_Large_Remote_Sensing_Imagery_Coarse-to-Fine_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **ZIP: An Efficient Zeroth-order Prompt Tuning for Black-box Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/31142)] | — |
| 2025 | ICCV | **ZipVL: Accelerating Vision-Language Models through Dynamic Token Sparsity** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/He_ZipVL_Accelerating_Vision-Language_Models_through_Dynamic_Token_Sparsity_ICCV_2025_paper.html)] | — |
| 2024 | ECCV | **Adapt without Forgetting: Distill Proximity from Dual Teachers in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1507)] | — |
| 2024 | ECCV | **An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2009)] | — |
| 2024 | ECCV | **FlexAttention for Efficient High-Resolution Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/371)] | — |
| 2024 | ECCV | **IVTP: Instruction-guided Visual Token Pruning for Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/759)] | — |
| 2024 | EMNLP | **Med-MoE: Mixture of Domain-Specific Experts for Lightweight Medical Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.221/)] | — |
| 2024 | ECCV | **Mind the Interference: Retaining Pre-trained Knowledge in Parameter Efficient Continual Learning of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1186)] | — |
| 2024 | EMNLP | **MIND: Multimodal Shopping Intention Distillation from Large Vision-language Models for E-commerce Purchase Understanding** | [[paper](https://aclanthology.org/2024.emnlp-main.446/)] | — |
| 2024 | ECCV | **MoMA: Multimodal LLM Adapter for Fast Personalized Image Generation** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2606)] | — |
| 2024 | EMNLP | **Preserving Multi-Modal Capabilities of Pre-trained VLMs for Improving Vision-Linguistic Compositionality** | [[paper](https://aclanthology.org/2024.emnlp-main.1062/)] | — |
| 2024 | ECCV | **Quantized Prompt for Efficient Generalization of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1500)] | — |
| 2024 | ECCV | **Select and Distill: Selective Dual-Teacher Knowledge Transfer for Continual Learning on Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1560)] | — |
| 2024 | ECCV | **Self-Adapting Large Visual-Language Models to Edge Devices across Visual Modalities** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1121)] | — |
| 2024 | EMNLP | **Towards Difficulty-Agnostic Efficient Transfer Learning for Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.124/)] | — |
| 2024 | EMNLP | **Vision-Language Model Fine-Tuning via Simple Parameter-Efficient Modification** | [[paper](https://aclanthology.org/2024.emnlp-main.797/)] | — |
| 2021 | NeurIPS | **Align Before Fuse: Vision and Language Representation Learning With Momentum Distillation** | [[paper](https://arxiv.org/abs/2107.07651)] [[code](https://github.com/salesforce/ALBEF)] | Salesforce Research |

### Grounding, Spatial, and Pixel Understanding
_(298 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | ICLR | **3D Aware Region Prompted Vision Language Model** | [[paper](https://iclr.cc/virtual/2026/poster/10010486)] | — |
| 2026 | ECCV | **3D FaceShell: Attribute Transfer in 3D Face Avatars as a VLM Defense Mechanism** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3820)] | — |
| 2026 | ECCV | **3D-Aware VLMs with Implicit and Explicit Geometries** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3224)] | — |
| 2026 | ICML | **3ViewSense: Spatial and Mental Perspective Reasoning from Orthographic Views in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zhan26b.html)] | — |
| 2026 | ICML | **A Close Look at Negative Label Guided Out-of-distribution Detection in Pre-trained Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/peng26i.html)] | — |
| 2026 | CVPR | **Abstract 3D Perception for Spatial Intelligence in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Abstract_3D_Perception_for_Spatial_Intelligence_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Active Exploring like a Pigeon: Reinforcing Spatial Reasoning via Agentic Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/deng26x.html)] | — |
| 2026 | ICML | **AffIn-Space: Learning Affine-Invariant Representations for 3D Spatial Understanding with MLLMs** | [[paper](https://proceedings.mlr.press/v306/lu26r.html)] | — |
| 2026 | ICML | **AnomSeer: Reinforcing Multimodal LLMs to Reason for Time-Series Anomaly Detection** | [[paper](https://proceedings.mlr.press/v306/zhang26aw.html)] | — |
| 2026 | CVPR | **Asking like Socrates: Socrates helps VLMs understand remote sensing images** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Shao_Asking_like_Socrates_Socrates_helps_VLMs_understand_remote_sensing_images_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Asymmetric Anchoring: Opening the Black Box of MLLMs for Forgery Detection** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5294)] | — |
| 2026 | CVPR | **Better, Stronger, Faster: Tackling the Trilemma in MLLM-based Segmentation with Simultaneous Textual Mask Prediction** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Better_Stronger_Faster_Tackling_the_Trilemma_in_MLLM-based_Segmentation_with_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yeh_Beyond_3D_VQAs_Injecting_3D_Spatial_Priors_into_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Beyond Atomic Layouts: Compositional Design Understanding with Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4079)] | — |
| 2026 | NeurIPS | **Beyond Single Expert: Harmonizing Diverse Visual Priors in MLLMs for Spatial Understanding** | [[paper](https://neurips.cc/virtual/2026/poster/150326)] | — |
| 2026 | ACL | **Beyond Unimodal Shortcuts: MLLMs as Cross-Modal Reasoners for Grounded Named Entity Recognition** | [[paper](https://aclanthology.org/2026.findings-acl.2162/)] | — |
| 2026 | CVPR | **Beyond Weak Supervision: MLLMs-Guided Graded Knowledge Distillation for Unsupervised Camouflaged Object Detection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Beyond_Weak_Supervision_MLLMs-Guided_Graded_Knowledge_Distillation_for_Unsupervised_Camouflaged_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/151100)] | — |
| 2026 | CVPR | **Boosting Vision-Language Models Towards Cross-Domain Incremental Object Detection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Boosting_Vision-Language_Models_Towards_Cross-Domain_Incremental_Object_Detection_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Break Visual-Linguistic Asymmetry: Unleashing VLM's Cross-Modal Potential for General Face Forgery Detection** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4883)] | — |
| 2026 | CVPR | **Breaking the Regional Perception Bottleneck of Multimodal Large Language Models via External Reasoning Framework** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Breaking_the_Regional_Perception_Bottleneck_of_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **CG-MLLM: Captioning and Generating 3D content via Multi-modal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/huang26be.html)] | — |
| 2026 | ACL | **Chain-of-Thought Degrades Visual Spatial Reasoning Capabilities of Multimodal LLMs** | [[paper](https://aclanthology.org/2026.acl-short.71/)] | — |
| 2026 | ECCV | **CL-Anomaly: Layer-Adaptive Mixture-of-Experts with Multimodal Large Language Model for Continual Learning in Anomaly Detection** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3905)] | — |
| 2026 | ICML | **CLIP Tricks You: Training-free Token Pruning for Efficient Pixel Grounding in Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/lee26e.html)] | — |
| 2026 | CVPR | **CodePercept: Code-Grounded Visual STEM Perception for MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Guan_CodePercept_Code-Grounded_Visual_STEM_Perception_for_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **ConfDet: Learning Reliable Confidence for MLLM-based Detection** | [[paper](https://neurips.cc/virtual/2026/poster/151261)] | — |
| 2026 | CVPR | **Consensus Entropy: Harnessing Multi-VLM Agreement for Self-Verifying and Self-Improving OCR** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Consensus_Entropy_Harnessing_Multi-VLM_Agreement_for_Self-Verifying_and_Self-Improving_OCR_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Contamination Detection for VLMs Using Multi‑Modal Semantic Perturbations** | [[paper](https://iclr.cc/virtual/2026/poster/10008121)] | — |
| 2026 | ACL | **CoreGaze: Core Subgraph-Driven Visual Gaze Diffusion for Training-Free Referring Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.57/)] | — |
| 2026 | ECCV | **CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5259)] | — |
| 2026 | ECCV | **DeCoPatch: Revealing Causal Latent Subspaces in Vision-Language Models for GUI Grounding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4189)] | — |
| 2026 | ICLR | **DepthLM: Metric Depth from Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009767)] | — |
| 2026 | NeurIPS | **Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry** | [[paper](https://neurips.cc/virtual/2026/poster/155220)] | — |
| 2026 | ICML | **Detached Skip-Links and $R$-Probe: Decoupling Feature Aggregation from Gradient Propagation for MLLM OCR** | [[paper](https://proceedings.mlr.press/v306/yuan26n.html)] | — |
| 2026 | ECCV | **DetPO: In-Context Learning with Multi-Modal LLMs for Few-Shot Object Detection** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3881)] | — |
| 2026 | ICML | **Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs** | [[paper](https://proceedings.mlr.press/v306/mo26c.html)] | — |
| 2026 | ICML | **DR$^2$Seg: Decomposed Two-Stage Rollouts for Efficient Reasoning Segmentation in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/he26e.html)] | — |
| 2026 | CVPR | **EgoMind: Activating Spatial Cognition through Linguistic Reasoning in MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_EgoMind_Activating_Spatial_Cognition_through_Linguistic_Reasoning_in_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **ElasticFit: Fit-Aware 3D Object Insertion via VLM Reasoning and Generative Adaptation** | [[paper](https://neurips.cc/virtual/2026/poster/154563)] | — |
| 2026 | CVPR | **Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhong_Eliciting_Complex_Spatial_Reasoning_in_MLLMs_through_Wide-Baseline_Matching_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Enhancing Geometric Perception in VLMs via Translator-Guided Reinforcement Learning** | [[paper](https://iclr.cc/virtual/2026/poster/10009812)] | — |
| 2026 | CVPR | **Enhancing Part-Level Point Grounding for Any Open-Source MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jhang_Enhancing_Part-Level_Point_Grounding_for_Any_Open-Source_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Entropy-Gradient Grounding: Training-Free Evidence Retrieval in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3559)] | — |
| 2026 | ECCV | **EraseLoRA: MLLM-Driven Foreground Exclusion and Background Subtype Aggregation for Dataset-Free Object Removal** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5267)] | — |
| 2026 | ICLR | **Error Notebook-Guided, Training-Free Part Retrieval in 3D CAD Assemblies via Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010204)] | — |
| 2026 | NeurIPS | **Few Contrastive Attention Heads Enable Visual Grounding in Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/156779)] | — |
| 2026 | ICML | **From Correspondence to Actions: Human-Like Multi-Image Spatial Reasoning in Multi-modal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/oi26a.html)] | — |
| 2026 | ECCV | **From Drop-off to Recovery: A Mechanistic Analysis of Segmentation in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4609)] | — |
| 2026 | ECCV | **From Reasoning to Pixels: Grounded Medical Multimodal LLMs for VQA and Segmentation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5720)] | — |
| 2026 | NeurIPS | **From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149559)] | — |
| 2026 | CVPR | **G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_G2VLM_Geometry_Grounded_Vision_Language_Model_with_Unified_3D_Reconstruction_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **GAP-MLLM: Geometry-Aligned Pre-training for Activating 3D Spatial Perception in Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3455)] | — |
| 2026 | CVPR | **Generate, Analyze, and Refine: Training-Free Sound Source Localization via MLLM Meta-Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Park_Generate_Analyze_and_Refine_Training-Free_Sound_Source_Localization_via_MLLM_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **GeoDiT: A Diffusion-based Vision-Language Model for Geospatial Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_GeoDiT_A_Diffusion-based_Vision-Language_Model_for_Geospatial_Understanding_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Global Graph-Validated Optimization for VLM-based 3D Indoor Scene Generation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4122)] | — |
| 2026 | EMNLP | **Grammar of the Wave: Towards Explainable Multivariate Time Series Event Detection via Neuro-Symbolic VLM Agents** | [[paper](https://aclanthology.org/2026.emnlp-main.290/)] | — |
| 2026 | ICLR | **Grasp Any Region: Towards Precise, Contextual Pixel Understanding for Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010460)] | — |
| 2026 | NeurIPS | **GReFEM: Multimodal LLMs as Zero-Shot Semantic Assistants for Physics-Guided 3D Mesh Refinement** | [[paper](https://neurips.cc/virtual/2026/poster/154294)] [[code](https://github.com/kbali1297/GReFEM)] | — |
| 2026 | CVPR | **Grounded 3D-Aware Spatial Vision-Language Modeling** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_Grounded_3D-Aware_Spatial_Vision-Language_Modeling_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Grounded Chain-of-Thought for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Grounded_Chain-of-Thought_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Grounding Everything in Tokens for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ren_Grounding_Everything_in_Tokens_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Group3D: MLLM-Guided Semantic Grouping for Open-Vocabulary 3D Object Detection** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4759)] | — |
| 2026 | CVPR | **HAMMER: Harnessing MLLMs via Cross-Modal Integration for Intention-Driven 3D Affordance Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yao_HAMMER_Harnessing_MLLMs_via_Cross-Modal_Integration_for_Intention-Driven_3D_Affordance_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **HiLoc: A Hierarchical Representation Method for Spatial Localization in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/152158)] | — |
| 2026 | ACL | **HisDoc-OCR: Restoring Visual Grounding in MLLMs for Chinese Historical Document OCR** | [[paper](https://aclanthology.org/2026.findings-acl.301/)] | — |
| 2026 | CVPR | **HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_HiSpatial_Taming_Hierarchical_3D_Spatial_Understanding_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **How Do Medical MLLMs Fail? A Study on Visual Grounding in Medical Images** | [[paper](https://iclr.cc/virtual/2026/poster/10008399)] | — |
| 2026 | CVPR | **IBISAgent: Reinforcing Pixel-Level Visual Reasoning in MLLMs for Universal Biomedical Object Referring and Segmentation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_IBISAgent_Reinforcing_Pixel-Level_Visual_Reasoning_in_MLLMs_for_Universal_Biomedical_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Imagine3D-LLM: Teaching MLLMs to Imagine 3D Scenes Before Answering** | [[paper](https://neurips.cc/virtual/2026/poster/149868)] | — |
| 2026 | ICLR | **InternSpatial: A Comprehensive Dataset for Spatial Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010062)] | — |
| 2026 | ICML | **iVGR: Internalizing Visually Grounded Reasoning for MLLMs with Reinforcement Learning** | [[paper](https://proceedings.mlr.press/v306/zhang26je.html)] | — |
| 2026 | ACL | **KG-ViP: Bridging Knowledge Grounding and Visual Perception in Multi-modal LLMs for Visual Question Answering** | [[paper](https://aclanthology.org/2026.acl-long.1622/)] | — |
| 2026 | ECCV | **Kilometer-Vision: A New Frontier for Large-Scale Spatial Awareness in VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5940)] | — |
| 2026 | ECCV | **Know3D: Prompting 3D Generation with Knowledge from Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3841)] | — |
| 2026 | EMNLP | **Knowing Isn’t Always Saying: When Do Spatial Encodings Reach Answers in Vision-Language Models?** | [[paper](https://aclanthology.org/2026.emnlp-main.2319/)] | — |
| 2026 | ICML | **Left–Right Symmetry Breaking in CLIP-Style Vision-Language Models Trained on Synthetic Spatial-Relation Data** | [[paper](https://proceedings.mlr.press/v306/yamamoto26a.html)] | — |
| 2026 | ECCV | **LEGO-Puzzles: How Good Are MLLMs at Multi-Step Spatial Reasoning?** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5613)] | — |
| 2026 | ICLR | **LINK: Learning Instance-level Knowledge from Vision-Language Models for Human-Object Interaction Detection** | [[paper](https://iclr.cc/virtual/2026/poster/10010853)] | — |
| 2026 | CVPR | **M3DocDep: Multi-modal, Multi-page, Multi-document Dependency Chunking with Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Shin_M3DocDep_Multi-modal_Multi-page_Multi-document_Dependency_Chunking_with_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Mechanisms of Object Localization in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Schaumloffel_Mechanisms_of_Object_Localization_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Med-Scout: Curing MLLMs’ Geometric Blindness in Medical Perception via Geometry-Aware RL Post-Training** | [[paper](https://proceedings.mlr.press/v306/liu26q.html)] | — |
| 2026 | CVPR | **MedMO: Grounding and Understanding Multimodal Large Language Model for Medical Images** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Deria_MedMO_Grounding_and_Understanding_Multimodal_Large_Language_Model_for_Medical_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **MedSIGHT: Towards Grounded Visual Comprehension in Medical Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/chang26b.html)] | — |
| 2026 | CVPR | **Merge3D: Efficient 3D Multimodal LLMs via Joint 2D-3D Token Merging** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Pan_Merge3D_Efficient_3D_Multimodal_LLMs_via_Joint_2D-3D_Token_Merging_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **MetaSpatial: Reinforcing 3D Spatial Reasoning in VLMs for the Metaverse** | [[paper](https://iclr.cc/virtual/2026/poster/10010660)] | — |
| 2026 | ECCV | **Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4398)] | — |
| 2026 | NeurIPS | **MLLM Makes Strong Backbone for Multi-Modal Object Detection** | [[paper](https://neurips.cc/virtual/2026/poster/148801)] | — |
| 2026 | CVPR | **MLLMSplat: A 2D MLLM-Powered Framework for 3D Gaussian Splatting Understanding, Generation, and Editing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiu_MLLMSplat_A_2D_MLLM-Powered_Framework_for_3D_Gaussian_Splatting_Understanding_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Modality-Depth Routing for Visual Reasoning in VLM Post-Training** | [[paper](https://neurips.cc/virtual/2026/poster/150494)] | — |
| 2026 | ECCV | **Molmo-Point: Better Pointing for VLMs with Grounding Tokens** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4983)] | — |
| 2026 | CVPR | **MonoVLM: Monocular 3D Visual Grounding with Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Qu_MonoVLM_Monocular_3D_Visual_Grounding_with_Vision_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Multi-SpatialMLLM: Multi-Frame Spatial Understanding with Multi-Modal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_Multi-SpatialMLLM_Multi-Frame_Spatial_Understanding_with_Multi-Modal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Multi-view Relational Distillation for Spatial Reasoning with Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/152091)] | — |
| 2026 | ECCV | **MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5718)] | — |
| 2026 | ECCV | **NegAS: Negative Label Guided Attention and Scoring for Out-of-Distribution Object Detection with Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3940)] | — |
| 2026 | ICLR | **Nüwa: Mending the Spatial Integrity Torn by VLM Token Pruning** | [[paper](https://iclr.cc/virtual/2026/poster/10010883)] | — |
| 2026 | ICLR | **On the Generalization Capacities of MLLMs for Spatial Intelligence** | [[paper](https://iclr.cc/virtual/2026/poster/10010797)] | — |
| 2026 | NeurIPS | **P$^3$-VLM: A Point-based Alternative for Grounded 3D Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/151816)] | — |
| 2026 | ECCV | **PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4323)] | — |
| 2026 | ICLR | **Part-X-MLLM: Part-aware 3D Multimodal Large Language Model** | [[paper](https://iclr.cc/virtual/2026/poster/10009035)] | — |
| 2026 | CVPR | **PETAR: Localized Findings Generation with Mask-Aware Vision-Language Modeling for PET Automated Reporting** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Maqbool_PETAR_Localized_Findings_Generation_with_Mask-Aware_Vision-Language_Modeling_for_PET_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **PGT: Procedurally Generated Tasks for improving visual grounding in MLLMs** | [[paper](https://proceedings.mlr.press/v306/assouel26a.html)] | — |
| 2026 | ICML | **PhaseCoder: Microphone Geometry-Agnostic Spatial Audio Understanding for Multimodal LLMs** | [[paper](https://proceedings.mlr.press/v306/dementyev26a.html)] | — |
| 2026 | ACL | **PlaM: Training-Free Plateau-Guided Model Merging for Better Visual Grounding in MLLMs** | [[paper](https://aclanthology.org/2026.findings-acl.1056/)] | — |
| 2026 | CVPR | **Point Cloud as a Foreign Language for Multi-modal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Paul_Point_Cloud_as_a_Foreign_Language_for_Multi-modal_Large_Language_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **PointAlign: Feature-Level Alignment Regularization for 3D Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Su_PointAlign_Feature-Level_Alignment_Regularization_for_3D_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Pointing at Parts: Training-Free Few-Shot Grounding in Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tsai_Pointing_at_Parts_Training-Free_Few-Shot_Grounding_in_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Pose-RFT: Aligning MLLMs for 3D Pose Generation via Hybrid Action Reinforcement Fine-Tuning** | [[paper](https://iclr.cc/virtual/2026/poster/10008305)] | — |
| 2026 | ICML | **Position Is All You Need: A Free Lunch Token Compression Strategy for MLLM-based Referring Expression Segmentation** | [[paper](https://proceedings.mlr.press/v306/liu26gt.html)] | — |
| 2026 | ICLR | **PostAlign: Multimodal Grounding as a Corrective Lens for MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10006462)] | — |
| 2026 | CVPR | **PP-OCRv5: A Specialized 5M-Parameter Model Rivaling Billion-Parameter Vision-Language Models on OCR Tasks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cui_PP-OCRv5_A_Specialized_5M-Parameter_Model_Rivaling_Billion-Parameter_Vision-Language_Models_on_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Proxy3D: Efficient 3D Representations for Vision-Language Models via Semantic Clustering and Alignment** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_Proxy3D_Efficient_3D_Representations_for_Vision-Language_Models_via_Semantic_Clustering_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **PseudoGD: Enhancing Spatial Reasoning in Vision-Language Models through Pseudo Geometric Knowledge Distillation** | [[paper](https://aclanthology.org/2026.findings-acl.1539/)] | — |
| 2026 | NeurIPS | **QGround: Condition-Wise Evidence Aggregation for 3D Grounding with 2D VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/154571)] | — |
| 2026 | ECCV | **Qwen-3D: A Generalist 3D Vision-Language Model for Spatial Understanding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3901)] | — |
| 2026 | CVPR | **REALM: An MLLM-Agent Framework for Open World 3D Reasoning Segmentation and Editing on Gaussian Splatting** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_REALM_An_MLLM-Agent_Framework_for_Open_World_3D_Reasoning_Segmentation_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Reasoning-based Spatial Prior (RSP): Learning Spatial Priors from Multimodal LLMs for Object Detection** | [[paper](https://neurips.cc/virtual/2026/poster/154145)] | — |
| 2026 | ICLR | **Ref-Adv: Exploring MLLM Visual Reasoning in Referring Expression Tasks** | [[paper](https://iclr.cc/virtual/2026/poster/10007986)] | — |
| 2026 | ECCV | **Region-Aware Multimodal Large Language Model via SlowFast Tokenization and Pseudo-Mask Guidance for 3D CT Report Generation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5301)] | — |
| 2026 | ACL | **ReLook: Vision-Grounded RL with a Multimodal LLM Critic for Agentic Web Coding** | [[paper](https://aclanthology.org/2026.acl-long.1167/)] | — |
| 2026 | ICML | **Respecting Modality Gap in Post-hoc Out-of-distribution Detection with Pre-trained Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/hu26aq.html)] | — |
| 2026 | CVPR | **Rethinking MLLM Itself as a Segmenter with a Single Segmentation Token** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Rethinking_MLLM_Itself_as_a_Segmenter_with_a_Single_Segmentation_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Revealing the Seen, Imagining the Beyond: A Survey of Image-Grounded Chain-of-Thought Reasoning in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.acl-long.2087/)] | — |
| 2026 | ACL | **RoboFailRing: Retrieval-Augmented and Language Grounding Failure Detection for VLM-enabled Robotic Manipulation** | [[paper](https://aclanthology.org/2026.acl-long.602/)] | — |
| 2026 | CVPR | **S$^2$-MLLM: Boosting Spatial Reasoning Capability of MLLMs for 3D Visual Grounding with Structural Guidance** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_S2-MLLM_Boosting_Spatial_Reasoning_Capability_of_MLLMs_for_3D_Visual_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **SAM-Veteran: An MLLM-Based Human-like SAM Agent for Reasoning Segmentation** | [[paper](https://iclr.cc/virtual/2026/poster/10007418)] | — |
| 2026 | NeurIPS | **Seeing Together: Multi-Robot Cooperative Egocentric Spatial Reasoning with Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/154994)] | — |
| 2026 | ICLR | **Self-Refining Vision Language Model for Robotic Failure Detection and Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10007851)] | — |
| 2026 | NeurIPS | **SF-DST: Adapting Vision-Language Models for Anomaly Detection via Asymmetric Modulation and A-LoRA** | [[paper](https://neurips.cc/virtual/2026/poster/151642)] | — |
| 2026 | CVPR | **Simple-ViLMedSAM: Simple Text Prompts Meet Vision-Language Models for Medical Image Segmentation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Qian_Simple-ViLMedSAM_Simple_Text_Prompts_Meet_Vision-Language_Models_for_Medical_Image_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **SimpleOCR: Rendering Visual Questions to Teach MLLMs to Read** | [[paper](https://aclanthology.org/2026.findings-acl.519/)] | — |
| 2026 | CVPR | **SketchRevive: Fine-Grained Pixel-to-Vector Sketch Completion with Diffusion-Prior-Guided Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zuo_SketchRevive_Fine-Grained_Pixel-to-Vector_Sketch_Completion_with_Diffusion-Prior-Guided_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Smooth Operator: Smooth Verifiable Reward Activates Spatial Reasoning Ability of Vision-Language Model** | [[paper](https://aclanthology.org/2026.emnlp-main.1660/)] | — |
| 2026 | CVPR | **SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **SpaceMind: Camera-Guided Modality Fusion for Spatial Reasoning in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_SpaceMind_Camera-Guided_Modality_Fusion_for_Spatial_Reasoning_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes** | [[paper](https://iclr.cc/virtual/2026/poster/10008200)] | — |
| 2026 | ICLR | **SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010086)] | — |
| 2026 | CVPR | **SpatialStack: Layered Geometry-Language Fusion for 3D VLM Spatial Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_SpatialStack_Layered_Geometry-Language_Fusion_for_3D_VLM_Spatial_Reasoning_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **SpatialTree: How Spatial Intelligence Branches Out in MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiao_SpatialTree_How_Spatial_Intelligence_Branches_Out_in_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wu26bi.html)] | — |
| 2026 | ICLR | **SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10007175)] | — |
| 2026 | CVPR | **STAR-R1: Multi-View Spatial TrAnsformation Reasoning by Reinforcing Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_STAR-R1_Multi-View_Spatial_TrAnsformation_Reasoning_by_Reinforcing_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3538)] | — |
| 2026 | ECCV | **SWIFT: Spatial-Window Integrated Frequency-aware Token Pruning for Efficient MLLMs on Edge Devices** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3307)] | — |
| 2026 | ICLR | **Teaching VLMs to Admit Uncertainty in OCR from Lossy Visual Inputs** | [[paper](https://iclr.cc/virtual/2026/poster/10006400)] | — |
| 2026 | ICML | **Textual Supervision Enhances Geospatial Representations in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/locatelli26a.html)] | — |
| 2026 | ICML | **TGV-KV: Text-Grounded KV Eviction for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/liu26ar.html)] | — |
| 2026 | EMNLP | **Think, Act, Build: An Agentic Framework with Vision Language Models for Zero-Shot 3D Visual Grounding** | [[paper](https://aclanthology.org/2026.emnlp-main.649/)] | — |
| 2026 | ECCV | **Token-Based Affordance Grounding with Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3304)] | — |
| 2026 | ECCV | **Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3404)] | — |
| 2026 | ECCV | **UC-VLM: Consistency-Driven Learning for AI-Generated Image Detection with Vision-Language Large Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5204)] | — |
| 2026 | NeurIPS | **Uncovering and Shaping the Latent Representation of 3D Scene Topology in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/148612)] | — |
| 2026 | CVPR | **UniChange: Unifying Change Detection with Multimodal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_UniChange_Unifying_Change_Detection_with_Multimodal_Large_Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Unleashing Multimodal Large Language Models for Training-free HOI Detection in the Wild** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5582)] | — |
| 2026 | ACL | **Unleashing Spatial Reasoning in Multimodal Large Language Models via Textual Representation Guided Reasoning** | [[paper](https://aclanthology.org/2026.acl-long.620/)] | — |
| 2026 | ACL | **Unveiling Inherent Visual Grounding in Multimodal LLMs for Text-Rich Images** | [[paper](https://aclanthology.org/2026.findings-acl.16/)] | — |
| 2026 | CVPR | **VGGDrive: Empowering Vision-Language Models with Cross-View Geometric Grounding for Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VGGDrive_Empowering_Vision-Language_Models_with_Cross-View_Geometric_Grounding_for_Autonomous_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Vision to Geometry: 3D Spatial Memory for Sequential Embodied MLLM Reasoning and Exploration** | [[paper](https://neurips.cc/virtual/2026/poster/149669)] | — |
| 2026 | NeurIPS | **VLM$^3$: Vision Language Models Are Native 3D Learners** | [[paper](https://neurips.cc/virtual/2026/poster/152219)] | — |
| 2026 | CVPR | **VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_VLM-3R_Vision-Language_Models_Augmented_with_Instruction-Aligned_3D_Reconstruction_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **VLM-Loc: Localization in Point Cloud Maps via Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Kang_VLM-Loc_Localization_in_Point_Cloud_Maps_via_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **VLM-Pruner: Buffering for Spatial Sparsity in an Efficient VLM Centrifugal Token Pruning Paradigm** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_VLM-Pruner_Buffering_for_Spatial_Sparsity_in_an_Efficient_VLM_Centrifugal_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **VLM4RSDet: Collaborative Optimization with Vision-Language Model for Enhancing Remote Sensing Object Detection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_VLM4RSDet_Collaborative_Optimization_with_Vision-Language_Model_for_Enhancing_Remote_Sensing_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Warm Up with a Rubric, Then Merge: Decoupling Grounding Gains from Reasoning Costs in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2148/)] | — |
| 2026 | ICML | **WatchLog: Efficient and Interpretable Event Reasoning for Endpoint Detection and Response Logs with Multimodal LLMs** | [[paper](https://proceedings.mlr.press/v306/zhou26al.html)] | — |
| 2026 | ACL | **When Background Matters: Breaking Medical Vision Language Models by Transferable Attack** | [[paper](https://aclanthology.org/2026.acl-long.1768/)] | — |
| 2026 | ECCV | **Where to Look Matters: Learning Influential Views for VLM-based 3D Visual Grounding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5244)] | — |
| 2026 | ICLR | **Where’s the Chicken? Unpacking Spatial Awareness in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10012109)] | — |
| 2026 | ECCV | **YesTrack: Referring Multi-Object Tracking via MLLM-based Yes/No Reasoning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3914)] | — |
| 2026 | CVPR | **Zero-Shot Depth Completion with Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yan_Zero-Shot_Depth_Completion_with_Vision-Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Zero-shot HOI Detection with MLLM-based Detector-agnostic Interaction Recognition** | [[paper](https://iclr.cc/virtual/2026/poster/10007431)] | — |
| 2025 | ICLR | **$\gamma-$MoD: Exploring Mixture-of-Depth Adaptation for Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28266)] | — |
| 2025 | ICML | **3D Question Answering via only 2D Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/wang25ef.html)] | — |
| 2025 | EMNLP | **3D-Aware Vision-Language Models Fine-Tuning with Geometric Distillation** | [[paper](https://aclanthology.org/2025.findings-emnlp.562/)] | — |
| 2025 | NeurIPS | **3DRS: MLLMs Need 3D-Aware Representation Supervision for Scene Understanding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/62133b95efaa6f10a5395eb10ca087cd-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Actial: Activate Spatial Reasoning Ability of Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/78e36c70d5051e9e271b00289624d709-Abstract-Conference.html)] | — |
| 2025 | ICCV | **AdvDreamer Unveils: Are Vision-Language Models Truly Ready for Real-World 3D Variations?** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ruan_AdvDreamer_Unveils_Are_Vision-Language_Models_Truly_Ready_for_Real-World_3D_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **AffordBot: 3D Fine-grained Embodied Reasoning via Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cd51b67dcb19db4e9f0022f500076b00-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **An Information-theoretical Framework for Understanding Out-of-distribution Detection with Pretrained Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/02d965b818b0567a3dab507dddbfb9ec-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Auxiliary Prompt Tuning of Vision-Language Models for Few-Shot Out-of-Distribution Detection** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Miao_Auxiliary_Prompt_Tuning_of_Vision-Language_Models_for_Few-Shot_Out-of-Distribution_Detection_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Better Tokens for Better 3D: Advancing Vision-Language Modeling in 3D Medical Imaging** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c4861cc81b768dc36a676fceed8f7672-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Bilateral Collaboration with Large Vision-Language Models for Open Vocabulary Human-Object Interaction Detection** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Hu_Bilateral_Collaboration_with_Large_Vision-Language_Models_for_Open_Vocabulary_Human-Object_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Bootstrapping Grounded Chain-of-Thought in Multimodal LLMs for Data-Efficient Model Adaptation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xia_Bootstrapping_Grounded_Chain-of-Thought_in_Multimodal_LLMs_for_Data-Efficient_Model_Adaptation_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **CALICO: Part-Focused Semantic Co-Segmentation with Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Nguyen_CALICO_Part-Focused_Semantic_Co-Segmentation_with_Large_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Can Multimodal Large Language Models Understand Spatial Relations?** | [[paper](https://aclanthology.org/2025.acl-long.31/)] | — |
| 2025 | ICLR | **Chain-of-region: Visual Language Models Need Details for Diagram Analysis** | [[paper](https://iclr.cc/virtual/2025/poster/29954)] | — |
| 2025 | ICCV | **ChartPoint: Guiding MLLMs with Grounding Reflection for Chart Reasoning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xu_ChartPoint_Guiding_MLLMs_with_Grounding_Reflection_for_Chart_Reasoning_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **CMIE: Combining MLLM Insights with External Evidence for Explainable Out-of-Context Misinformation Detection** | [[paper](https://aclanthology.org/2025.findings-acl.487/)] | — |
| 2025 | ICML | **CPCF: A Cross-Prompt Contrastive Framework for Referring Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/zhu25h.html)] | — |
| 2025 | NeurIPS | **DualCnst: Enhancing Zero-Shot Out-of-Distribution Detection via Text-Image Consistency in Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e2ee3cb9742aa92f2780d9e27649d270-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Dynam3D: Dynamic Layered 3D Tokens Empower VLM for Vision-and-Language Navigation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e1a1847e39a7b79b41199176b152f0e6-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Enhancing Spatial Reasoning in Multimodal Large Language Models through Reasoning-based Segmentation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ning_Enhancing_Spatial_Reasoning_in_Multimodal_Large_Language_Models_through_Reasoning-based_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Exploiting Vision Language Model for Training-Free 3D Point Cloud OOD Detection via Graph Score Propagation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Exploiting_Vision_Language_Model_for_Training-Free_3D_Point_Cloud_OOD_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **FA: Forced Prompt Learning of Vision-Language Models for Out-of-Distribution Detection** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_FA_Forced_Prompt_Learning_of_Vision-Language_Models_for_Out-of-Distribution_Detection_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **FakeShield: Explainable Image Forgery Detection and Localization via Multi-modal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28315)] | — |
| 2025 | NeurIPS | **Fine-Grained Preference Optimization Improves Spatial Reasoning in VLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1a17a06de88cf77f25cda0da91615a54-Abstract-Conference.html)] | — |
| 2025 | CVPR | **FireEdit: Fine-grained Instruction-based Image Editing via Region-aware Vision Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_FireEdit_Fine-grained_Instruction-based_Image_Editing_via_Region-aware_Vision_Language_Model_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Florence-VL: Enhancing Vision-Language Models with Generative Vision Encoder and Depth-Breadth Fusion** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_Florence-VL_Enhancing_Vision-Language_Models_with_Generative_Vision_Encoder_and_Depth-Breadth_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **FOCUS: Unified Vision-Language Modeling for Interactive Editing Driven by Referential Segmentation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3028874b502e8f088f7f5c47baa6d36b-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **ForgerySleuth: Empowering Multimodal Large Language Models for Image Manipulation Detection** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e0e25d425450b6fc8e34380de71b3aee-Abstract-Conference.html)] | — |
| 2025 | ICML | **From Thousands to Billions: 3D Visual Language Grounding via Render-Supervised Distillation from 2D VLMs** | [[paper](https://proceedings.mlr.press/v267/cao25a.html)] | — |
| 2025 | ICLR | **G-LLaVA: Solving Geometric Problem with Multi-Modal Large Language Model** | [[paper](https://iclr.cc/virtual/2025/poster/28274)] | — |
| 2025 | NeurIPS | **GEM: Empowering MLLM for Grounded ECG Understanding with Time Series and Images** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8798321486948322be2b4d658744ba72-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Generalized Few-shot 3D Point Cloud Segmentation with Vision-Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/An_Generalized_Few-shot_3D_Point_Cloud_Segmentation_with_Vision-Language_Model_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **Generating CAD Code with Vision-Language Models for 3D Designs** | [[paper](https://iclr.cc/virtual/2025/poster/30576)] | — |
| 2025 | EMNLP | **GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder** | [[paper](https://aclanthology.org/2025.findings-emnlp.414/)] | — |
| 2025 | EMNLP | **GeoPQA: Bridging the Visual Perception Gap in MLLMs for Geometric Reasoning** | [[paper](https://aclanthology.org/2025.findings-emnlp.1400/)] | — |
| 2025 | CVPR | **Global-Local Tree Search in VLMs for 3D Indoor Scene Generation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Deng_Global-Local_Tree_Search_in_VLMs_for_3D_Indoor_Scene_Generation_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **GRE Suite: Geo-localization Inference via Fine-Tuned Vision-Language Models and Enhanced Reasoning Chains** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/854a9ab0f323b841955e70ca383b27d1-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Ground-V: Teaching VLMs to Ground Complex Instructions in Pixels** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zong_Ground-V_Teaching_VLMs_to_Ground_Complex_Instructions_in_Pixels_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Grounding Multilingual Multimodal LLMs With Cultural Knowledge** | [[paper](https://aclanthology.org/2025.emnlp-main.1232/)] | — |
| 2025 | ICLR | **Grounding Multimodal Large Language Model in GUI World** | [[paper](https://iclr.cc/virtual/2025/poster/32092)] | — |
| 2025 | CVPR | **GroundingFace: Fine-grained Face Understanding via Pixel Grounding Multimodal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Han_GroundingFace_Fine-grained_Face_Understanding_via_Pixel_Grounding_Multimodal_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **HOLa: Zero-Shot HOI Detection with Low-Rank Decomposed VLM Feature Adaptation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Lei_HOLa_Zero-Shot_HOI_Detection_with_Low-Rank_Decomposed_VLM_Feature_Adaptation_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **How Do Large Vision-Language Models See Text in Image? Unveiling the Distinctive Role of OCR Heads** | [[paper](https://aclanthology.org/2025.emnlp-main.1032/)] | — |
| 2025 | ACL | **Improving MLLM’s Document Image Machine Translation via Synchronously Self-reviewing Its OCR Proficiency** | [[paper](https://aclanthology.org/2025.findings-acl.1213/)] | — |
| 2025 | ICCV | **Instruction-Grounded Visual Projectors for Continual Learning of Generative Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Jin_Instruction-Grounded_Visual_Projectors_for_Continual_Learning_of_Generative_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **InstructSeg: Unifying Instructed Visual Segmentation with Multi-modal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wei_InstructSeg_Unifying_Instructed_Visual_Segmentation_with_Multi-modal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Kestrel: 3D Multimodal LLM for Part-Aware Grounded Description** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ahmed_Kestrel_3D_Multimodal_LLM_for_Part-Aware_Grounded_Description_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **LayoutVLM: Differentiable Optimization of 3D Layout via Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **LLaVA-SP: Enhancing Visual Representation with Visual Spatial Tokens for MLLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Lou_LLaVA-SP_Enhancing_Visual_Representation_with_Visual_Spatial_Tokens_for_MLLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **LLM-wrapper: Black-Box Semantic-Aware Adaptation of Vision-Language Models for Referring Expression Comprehension** | [[paper](https://iclr.cc/virtual/2025/poster/29739)] | — |
| 2025 | ACL | **Migician: Revealing the Magic of Free-Form Multi-Image Grounding in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.512/)] | — |
| 2025 | CVPR | **MIMO: A Medical Vision Language Model with Visual Referring Multimodal Input and Pixel Grounding Multimodal Output** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_MIMO_A_Medical_Vision_Language_Model_with_Visual_Referring_Multimodal_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **MLLM-For3D: Adapting Multimodal Large Language Model for 3D Reasoning Segmentation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4f0a2a0b2ca6ffd5c8d5de26d3e8d54d-Abstract-Conference.html)] | — |
| 2025 | ICCV | **MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Daxberger_MM-Spatial_Exploring_3D_Spatial_Understanding_in_Multimodal_LLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Normal and Abnormal Pathology Knowledge-Augmented Vision-Language Model for Anomaly Detection in Pathology Images** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Song_Normal_and_Abnormal_Pathology_Knowledge-Augmented_Vision-Language_Model_for_Anomaly_Detection_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Out of Sight, Not Out of Context? Egocentric Spatial Reasoning in VLMs Across Disjoint Frames** | [[paper](https://aclanthology.org/2025.emnlp-main.816/)] | — |
| 2025 | ICCV | **p-MoD: Building Mixture-of-Depths MLLMs via Progressive Ratio Decay** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_p-MoD_Building_Mixture-of-Depths_MLLMs_via_Progressive_Ratio_Decay_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **PhysSplat: Efficient Physics Simulation for 3D Scenes via MLLM-Guided Gaussian Splatting** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhao_PhysSplat_Efficient_Physics_Simulation_for_3D_Scenes_via_MLLM-Guided_Gaussian_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Pixels Versus Priors: Controlling Knowledge Priors in Vision-Language Models through Visual Counterfacts** | [[paper](https://aclanthology.org/2025.emnlp-main.1262/)] | — |
| 2025 | NeurIPS | **Praxis-VLM: Vision-Grounded Decision Making via Text-Driven Reinforcement Learning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0354767c6386386be17cabe4fc59711b-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Prompt as Knowledge Bank: Boost Vision-language model via Structural Representation for zero-shot medical detection** | [[paper](https://iclr.cc/virtual/2025/poster/28543)] | — |
| 2025 | ACL | **R-VLM: Region-Aware Vision Language Model for Precise GUI Grounding** | [[paper](https://aclanthology.org/2025.findings-acl.501/)] | — |
| 2025 | ACL | **RATE-Nav: Region-Aware Termination Enhancement for Zero-shot Object Navigation with Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.341/)] | — |
| 2025 | NeurIPS | **Recognition through Reasoning: Reinforcing Image Geo-localization with Large Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/59b6ba30f798d034a739297e3acbf5ae-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Reinforcing Spatial Reasoning in Vision-Language Models with Interwoven Thinking and Visual Drawing** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d2f2ca2c305e1a9c29bf00a676f0a500-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/29416b66c2149872b9d1415a3fd2c5e0-Abstract-Conference.html)] | — |
| 2025 | CVPR | **RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **ROD-MLLM: Towards More Reliable Object Detection in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yin_ROD-MLLM_Towards_More_Reliable_Object_Detection_in_Multimodal_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **ROVI: A VLM-LLM Re-Captioned Dataset for Open-Vocabulary Instance-Grounded Text-to-Image Generation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Peng_ROVI_A_VLM-LLM_Re-Captioned_Dataset_for_Open-Vocabulary_Instance-Grounded_Text-to-Image_Generation_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/30bc3a3a44c9d2e3f32e6dd1cd18f552-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **See&Trek: Training-Free Spatial Prompting for Multimodal Large Language Model** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/59a9cc95f046e9125d8816ef971873e7-Abstract-Conference.html)] | — |
| 2025 | CVPR | **SegAgent: Exploring Pixel Understanding Capabilities in MLLMs by Imitating Human Annotator Trajectories** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_SegAgent_Exploring_Pixel_Understanding_Capabilities_in_MLLMs_by_Imitating_Human_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **SeqAfford: Sequential 3D Affordance Reasoning via Multimodal Large Language Model** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yu_SeqAfford_Sequential_3D_Affordance_Reasoning_via_Multimodal_Large_Language_Model_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **ShapeLLM-Omni: A Native Multimodal LLM for 3D Generation and Understanding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/80b3224c35ad857b951b8bfccfd32fa5-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **SheetDesigner: MLLM-Powered Spreadsheet Layout Generation with Rule-Based and Vision-Based Reflection** | [[paper](https://aclanthology.org/2025.emnlp-main.957/)] | — |
| 2025 | NeurIPS | **SpaceServe: Spatial Multiplexing of Complementary Encoders and Decoders for Multimodal LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/720e7ebc49c84252abc0754dddf80976-Abstract-Conference.html)] | — |
| 2025 | ACL | **SpaRE: Enhancing Spatial Reasoning in Vision-Language Models with Synthetic Data** | [[paper](https://aclanthology.org/2025.acl-long.387/)] | — |
| 2025 | EMNLP | **Sparkle: Mastering Basic Spatial Capabilities in Vision Language Models Elicits Generalization to Spatial Reasoning** | [[paper](https://aclanthology.org/2025.findings-emnlp.217/)] | — |
| 2025 | ICCV | **Spatial Preference Rewarding for MLLMs Spatial Understanding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Qiu_Spatial_Preference_Rewarding_for_MLLMs_Spatial_Understanding_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/142b166c8b18b43774c4f0e0c1e9948e-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b3732a13897c4cea145c3bdece80de64-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Struct2D: A Perception-Guided Framework for Spatial Reasoning in MLLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c5e32a616299bb4484d477dc6cdb393c-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Teaching VLMs to Localize Specific Objects from In-context Examples** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Doveh_Teaching_VLMs_to_Localize_Specific_Objects_from_In-context_Examples_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Test-Time Adaptation of Vision-Language Models for Open-Vocabulary Semantic Segmentation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6c5b82193c5d8e6aa5806239676ddc97-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Token-Efficient VLM: High-Resolution Image Understanding via Dynamic Region Proposal** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_Token-Efficient_VLM_High-Resolution_Image_Understanding_via_Dynamic_Region_Proposal_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Toward Fair and Accurate Cross-Domain Medical Image Segmentation: A VLM-Driven Active Domain Adaptation Paradigm** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Toward_Fair_and_Accurate_Cross-Domain_Medical_Image_Segmentation_A_VLM-Driven_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Towards Zero-Shot Anomaly Detection and Reasoning with Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xu_Towards_Zero-Shot_Anomaly_Detection_and_Reasoning_with_Multimodal_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **TWIST & SCOUT: Grounding Multimodal LLM-Experts by Forget-Free Tuning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Bhowmik_TWIST__SCOUT_Grounding_Multimodal_LLM-Experts_by_Forget-Free_Tuning_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Unlocking the Capabilities of Large Vision-Language Models for Generalizable and Explainable Deepfake Detection** | [[paper](https://proceedings.mlr.press/v267/yu25d.html)] | — |
| 2025 | ICLR | **VCR: A Task for Pixel-Level Complex Reasoning in Vision Language Models via Restoring Occluded Text** | [[paper](https://iclr.cc/virtual/2025/poster/28154)] | — |
| 2025 | ICCV | **VLDrive: Vision-Augmented Lightweight MLLMs for Efficient Language-grounded Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_VLDrive_Vision-Augmented_Lightweight_MLLMs_for_Efficient_Language-grounded_Autonomous_Driving_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **VLForgery Face Triad: Detection, Localization and Attribution via Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ee94bf235482e4c1f689c04c81656dbf-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **VLM-R³: Region Recognition, Reasoning, and Refinement for Enhanced Multimodal Chain-of-Thought** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5c4e0e38691e2aa08bba4cefc4c6e852-Abstract-Conference.html)] | — |
| 2025 | ICML | **Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas** | [[paper](https://proceedings.mlr.press/v267/chen25cr.html)] | — |
| 2025 | CVPR | **Your Large Vision-Language Model Only Needs A Few Attention Heads For Visual Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Kang_Your_Large_Vision-Language_Model_Only_Needs_A_Few_Attention_Heads_CVPR_2025_paper.html)] | — |
| 2024 | ECCV | **AddressCLIP: Empowering Vision-Language Models for City-wide Image Address Localization** | [[paper](https://eccv.ecva.net/virtual/2024/poster/354)] | — |
| 2024 | ECCV | **BlenderAlchemy: Editing 3D Graphics with Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/190)] | — |
| 2024 | EMNLP | **By My Eyes: Grounding Multimodal Large Language Models with Sensor Data via Visual Prompting** | [[paper](https://aclanthology.org/2024.emnlp-main.133/)] | — |
| 2024 | ECCV | **Contrastive Region Guidance: Improving Grounding in Vision-Language Models without Training** | [[paper](https://eccv.ecva.net/virtual/2024/poster/754)] | — |
| 2024 | ECCV | **Cross-Domain Semantic Segmentation on Inconsistent Taxonomy using VLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2628)] | — |
| 2024 | ECCV | **DEAL: Disentangle and Localize Concept-level Explanations for VLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/755)] | — |
| 2024 | EMNLP | **Deciphering Cognitive Distortions in Patient-Doctor Mental Health Conversations: A Multimodal LLM-Based Detection and Reasoning Framework** | [[paper](https://aclanthology.org/2024.emnlp-main.1256/)] | — |
| 2024 | ECCV | **DetToolChain: A New Prompting Paradigm to Unleash Detection Ability of MLLM** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2251)] | — |
| 2024 | EMNLP | **DocEdit-v2: Document Structure Editing Via Multimodal LLM Grounding** | [[paper](https://aclanthology.org/2024.emnlp-main.867/)] | — |
| 2024 | ECCV | **Ferret-UI: Grounded Mobile UI Understanding with Multimodal LLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/749)] | — |
| 2024 | ICLR | **Ferret: Refer and Ground Anything Anywhere at Any Granularity** | [[paper](https://arxiv.org/abs/2310.07704)] [[code](https://github.com/apple/ml-ferret)] | Apple |
| 2024 | EMNLP | **GeoGPT4V: Towards Geometric Multi-modal Large Language Models with Geometric Image Generation** | [[paper](https://aclanthology.org/2024.emnlp-main.44/)] | — |
| 2024 | CVPR | **GLaMM: Pixel Grounding Large Multimodal Model** | [[paper](https://arxiv.org/abs/2311.03356)] [[code](https://github.com/mbzuai-oryx/groundingLMM)] | MBZUAI |
| 2024 | ECCV | **Groma: Localized Visual Tokenization for Grounding Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1114)] | — |
| 2024 | ICLR | **KOSMOS-2: Grounding Multimodal Large Language Models to the World** | [[paper](https://arxiv.org/abs/2306.14824)] [[code](https://github.com/microsoft/unilm/tree/master/kosmos-2)] | Microsoft Research |
| 2024 | ECCV | **LAPT: Label-driven Automated Prompt Tuning for OOD Detection with Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1510)] | — |
| 2024 | CVPR | **LISA: Reasoning Segmentation via Large Language Model** | [[paper](https://arxiv.org/abs/2308.00692)] [[code](https://github.com/dvlab-research/LISA)] | The Chinese University of Hong Kong |
| 2024 | EMNLP | **Multimodal Misinformation Detection by Learning from Synthetic Data with Multimodal LLMs** | [[paper](https://aclanthology.org/2024.findings-emnlp.613/)] | — |
| 2024 | ACL | **Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond** | [[paper](https://arxiv.org/abs/2308.12966)] [[code](https://github.com/QwenLM/Qwen-VL)] | Alibaba Cloud |
| 2024 | EMNLP | **Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.947/)] | — |
| 2024 | ECCV | **REVISION: Rendering Tools Enable Spatial Fidelity in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/365)] | — |
| 2024 | ECCV | **SAM4MLLM: Enhance Multi-Modal Large Language Model for Referring Expression Segmentation** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1139)] | — |
| 2024 | EMNLP | **To Preserve or To Compress: An In-Depth Study of Connector Selection in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.325/)] | — |
| 2024 | EMNLP | **TopViewRS: Vision-Language Models as Top-View Spatial Reasoners** | [[paper](https://aclanthology.org/2024.emnlp-main.106/)] | — |
| 2024 | ECCV | **ViGoR: Improving Visual Grounding of Large Vision Language Models with Fine-Grained Reward Modeling** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1495)] | — |
| 2023 | CVPR | **Generalized Decoding for Pixel, Image, and Language** | [[paper](https://arxiv.org/abs/2212.11270)] [[code](https://github.com/microsoft/X-Decoder)] | Microsoft Research |
| 2023 | ICCV | **Grounding DINO: Marrying DINO With Grounded Pre-Training for Open-Set Object Detection** | [[paper](https://arxiv.org/abs/2303.05499)] [[code](https://github.com/IDEA-Research/GroundingDINO)] | IDEA Research |
| 2022 | CVPR | **Grounded Language-Image Pre-training** | [[paper](https://arxiv.org/abs/2112.03857)] [[code](https://github.com/microsoft/GLIP)] | Microsoft Research |
| 2022 | CVPR | **RegionCLIP: Region-based Language-Image Pretraining** | [[paper](https://arxiv.org/abs/2112.09106)] [[code](https://github.com/microsoft/RegionCLIP)] | Microsoft Research |
| 2021 | ICML | **ViLT: Vision-and-Language Transformer Without Convolution or Region Supervision** | [[paper](https://arxiv.org/abs/2102.03334)] [[code](https://github.com/dandelin/ViLT)] | NAVER AI Lab |

### Video, Temporal, and 4D Understanding
_(216 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | CVPR | **4DP-QA: Scalable QA for 4D Perception in Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cho_4DP-QA_Scalable_QA_for_4D_Perception_in_Vision_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **A Unified Image and Video Encoder for Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/154993)] | — |
| 2026 | CVPR | **Accelerating Streaming Video Large Language Models via Hierarchical Token Compression** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Accelerating_Streaming_Video_Large_Language_Models_via_Hierarchical_Token_Compression_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **AdaCodec: A Predictive Visual Code for Video MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/148821)] | — |
| 2026 | ECCV | **Adapting MLLMs for Nuanced Video Retrieval** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4071)] | — |
| 2026 | CVPR | **An Empirical Study on How Video-LLMs Answer Video Questions** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Gou_An_Empirical_Study_on_How_Video-LLMs_Answer_Video_Questions_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Behavior Pack Optimization for Video MLLM Post-Training** | [[paper](https://neurips.cc/virtual/2026/poster/150981)] | — |
| 2026 | ACL | **Black-Box Membership Inference Attacks for Video Training Data in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1820/)] | — |
| 2026 | ACL | **Bridging the Temporal Gap in Multimodal LLMs: Deeply Stacking Temporal Tokens for Audio-Visual Speech Recognition** | [[paper](https://aclanthology.org/2026.findings-acl.1381/)] | — |
| 2026 | NeurIPS | **BusterX: MLLM-Powered AI-Generated Video Forgery Detection and Explanation** | [[paper](https://neurips.cc/virtual/2026/poster/151123)] [[code](https://github.com/l8cv/BusterX)] | — |
| 2026 | NeurIPS | **Causal-VLM: Dense Causal Captioning in Videos** | [[paper](https://neurips.cc/virtual/2026/poster/139209)] | — |
| 2026 | CVPR | **Chain-of-Frames: Advancing Video Understanding in Multimodal LLMs via Frame-Aware Reasoning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ghazanfari_Chain-of-Frames_Advancing_Video_Understanding_in_Multimodal_LLMs_via_Frame-Aware_Reasoning_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **CurveStream: Boosting Streaming Video Understanding in MLLMs via Curvature-Aware Hierarchical Visual Memory Management** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5915)] | — |
| 2026 | ICLR | **Decomposed Attention Fusion in MLLMs for Training-free Video Reasoning Segmentation** | [[paper](https://iclr.cc/virtual/2026/poster/10011326)] | — |
| 2026 | ECCV | **DiaDem: Advancing Dialogue Descriptions in Audiovisual Video Captioning for Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3456)] | — |
| 2026 | ECCV | **Don't Let the Video Speak: Audio-Contrastive Preference Optimization for Audio-visual Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4991)] | — |
| 2026 | CVPR | **DrivePI: Spatial-aware 4D MLLM for Unified Autonomous Driving Understanding, Perception, Prediction and Planning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_DrivePI_Spatial-aware_4D_MLLM_for_Unified_Autonomous_Driving_Understanding_Perception_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Editing the Moving World: Model Editing for Video LLMs** | [[paper](https://aclanthology.org/2026.acl-long.274/)] | — |
| 2026 | ACL | **EMCompress: Video-LLMs with Endomorphic Multimodal Compression** | [[paper](https://aclanthology.org/2026.findings-acl.8/)] | — |
| 2026 | CVPR | **Enhancing Video Vision Language Model with Hippocampal Sensing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cao_Enhancing_Video_Vision_Language_Model_with_Hippocampal_Sensing_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Enhancing Visual Token Representations for Video Large Language Models via Training-free Spatial-Temporal Pooling and Gridding** | [[paper](https://iclr.cc/virtual/2026/poster/10009937)] | — |
| 2026 | ECCV | **ESC: Emotional Self-Correction for Reliable Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5933)] | — |
| 2026 | ECCV | **EventSTU: Event-Guided Efficient Spatio-Temporal Understanding for Video-LLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4847)] | — |
| 2026 | NeurIPS | **EVIDENT: Routing MLLM Adaptation through Entity-Grounded Visual Evidence for Cross-Domain Video Temporal Grounding** | [[paper](https://neurips.cc/virtual/2026/poster/150339)] | — |
| 2026 | ICLR | **FlashVID: Efficient Video Large Language Models via Training-free Tree-based Spatiotemporal Token Merging** | [[paper](https://iclr.cc/virtual/2026/poster/10010430)] | — |
| 2026 | CVPR | **FUSAR-GPT: A Spatiotemporal Feature-Embedded and Two-Stage Decoupled Visual Language Model for SAR Imagery** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_FUSAR-GPT_A_Spatiotemporal_Feature-Embedded_and_Two-Stage_Decoupled_Visual_Language_Model_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **GameVerse: Can Vision-Language Models Learn from Video-based Reflection?** | [[paper](https://proceedings.mlr.press/v306/zhang26dv.html)] | — |
| 2026 | ICLR | **GPT4Scene: Understand 3D Scenes from Videos with Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011913)] | — |
| 2026 | NeurIPS | **Grounding 3D Affordance from Human-Object-Interaction Videos via Multimodal Large Language Model** | [[paper](https://neurips.cc/virtual/2026/poster/150009)] [[code](https://github.com/hq-King/VideoAfford)] | — |
| 2026 | CVPR | **GroundVTS: Visual Token Sampling in Multimodal Large Language Models for Video Temporal Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_GroundVTS_Visual_Token_Sampling_in_Multimodal_Large_Language_Models_for_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **GTR: Guide-Then-Refine Token Compression for Training-Free Acceleration of Video-LLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5095)] | — |
| 2026 | ECCV | **HAS: Highlight-guided Attention Steering for Multimodal LLM Video Summarization** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5965)] | — |
| 2026 | EMNLP | **HIPPO: Accelerating Video Large Language Model Inference via Holistic-aware Parallel Speculative Decoding** | [[paper](https://aclanthology.org/2026.emnlp-main.155/)] | — |
| 2026 | ICLR | **Human-Object Interaction via Automatically Designed VLM-Guided Motion Policy** | [[paper](https://iclr.cc/virtual/2026/poster/10010016)] | — |
| 2026 | CVPR | **ID-Crafter: VLM-Grounded Online RL for Compositional Multi-Subject Video Generation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Pan_ID-Crafter_VLM-Grounded_Online_RL_for_Compositional_Multi-Subject_Video_Generation_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Incentivizing Versatile Video Reasoning in MLLMs via Data-Efficient Reinforcement Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Incentivizing_Versatile_Video_Reasoning_in_MLLMs_via_Data-Efficient_Reinforcement_Learning_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Incentivizing Vision Language Models to Search for Long Video Question Answering** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5917)] | — |
| 2026 | ICML | **Interpreting and Enhancing Emotional Circuits in Large Vision-Language Models via Cross-Modal Information Flow** | [[paper](https://proceedings.mlr.press/v306/zhang26fi.html)] | — |
| 2026 | NeurIPS | **Iris: Empowering Video MLLMs with High-Frequency Pose Priors via Spatiotemporal Binding** | [[paper](https://neurips.cc/virtual/2026/poster/149127)] | — |
| 2026 | ICLR | **Linear Mechanisms for Spatiotemporal Reasoning in Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011690)] | — |
| 2026 | ECCV | **Linear Scaling Video VLMs for Long Video Understanding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3243)] | — |
| 2026 | ICML | **MACD: Model-Aware Contrastive Decoding via Counterfactual Data for Video-LLMs** | [[paper](https://proceedings.mlr.press/v306/xiao26w.html)] | — |
| 2026 | EMNLP | **MARS: What Retrieval Signals Are Hidden in Multimodal Large Language Models for Text-Video Retrieval?** | [[paper](https://aclanthology.org/2026.emnlp-main.1347/)] | — |
| 2026 | NeurIPS | **Masked Diffusion Vision-Language Models for Temporal Action Localization** | [[paper](https://neurips.cc/virtual/2026/poster/149422)] | — |
| 2026 | CVPR | **MeToM: Metadata-Guided Token Merging for Efficient Video LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_MeToM_Metadata-Guided_Token_Merging_for_Efficient_Video_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **MLLM-4D: Towards Visual-based Spatial-Temporal Intelligence** | [[paper](https://proceedings.mlr.press/v306/yin26f.html)] | — |
| 2026 | ICLR | **MMDuet2: Enhancing Proactive Interaction of Video MLLMs with Multi-Turn Reinforcement Learning** | [[paper](https://iclr.cc/virtual/2026/poster/10007101)] | — |
| 2026 | CVPR | **Molmo2: Open Weights and Data for Vision-Language Models with Video Understanding and Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Clark_Molmo2_Open_Weights_and_Data_for_Vision-Language_Models_with_Video_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **MoPrune: Scene-Guided Motion-Aware Token Pruning for Efficient Video Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.344/)] | — |
| 2026 | CVPR | **MotionEnhancer: Leveraging Video Diffusion for Motion-Enhanced Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_MotionEnhancer_Leveraging_Video_Diffusion_for_Motion-Enhanced_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **MotionSight: Boosting Fine-Grained Motion Understanding in Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010300)] | — |
| 2026 | CVPR | **MSJoE: Jointly Evolving MLLM and Sampler for Efficient Long-Form Video Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_MSJoE_Jointly_Evolving_MLLM_and_Sampler_for_Efficient_Long-Form_Video_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **MVP: Enhancing Video Large Language Models via Self-supervised Masked Video Prediction** | [[paper](https://aclanthology.org/2026.acl-long.891/)] | — |
| 2026 | CVPR | **No Need For Real Anomaly: MLLM Empowered Zero-Shot Video Anomaly Detection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Dai_No_Need_For_Real_Anomaly_MLLM_Empowered_Zero-Shot_Video_Anomaly_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **On the Cultural Anachronism and Temporal Reasoning in Vision Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1514/)] | — |
| 2026 | CVPR | **ParallelVLM: Lossless Video-LLM Acceleration with Visual Alignment Aware Parallel Speculative Decoding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Kong_ParallelVLM_Lossless_Video-LLM_Acceleration_with_Visual_Alignment_Aware_Parallel_Speculative_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **PAS: A Training-Free Stabilizer for Temporal Encoding in Video LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_PAS_A_Training-Free_Stabilizer_for_Temporal_Encoding_in_Video_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Perceptual Projection Pruning: Diversity-Aware Video Token Pruning for Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5817)] | — |
| 2026 | ECCV | **PhyMAGIC: Physical Motion-Aware Generative Inference with Confidence-guided VLM** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5519)] | — |
| 2026 | NeurIPS | **PixFoundation 2.0: Do Video Multi-Modal LLMs Use Motion in Visual Grounding?** | [[paper](https://neurips.cc/virtual/2026/poster/139117)] | — |
| 2026 | ICML | **Position: Video LLMs Must Not Ignore the Pixel Dynamics in Plain Sight** | [[paper](https://proceedings.mlr.press/v306/moezzi26a.html)] | — |
| 2026 | CVPR | **R4: Retrieval-Augmented Reasoning for Vision-Language Models in 4D Spatio-Temporal Space** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sohn_R4_Retrieval-Augmented_Reasoning_for_Vision-Language_Models_in_4D_Spatio-Temporal_Space_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **ReMoRa: Multimodal Large Language Model based on Refined Motion Representation for Long-Video Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yashima_ReMoRa_Multimodal_Large_Language_Model_based_on_Refined_Motion_Representation_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **ReWatch-R1: Boosting Complex Video Reasoning in Large Vision-Language Models through Agentic Data Synthesis** | [[paper](https://iclr.cc/virtual/2026/poster/10006625)] | — |
| 2026 | ECCV | **RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3802)] | — |
| 2026 | CVPR | **SARL-STG: A Spatially Aware Reinforcement Learning Framework for Refining MLLMs in Spatio-Temporal Video Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Gao_SARL-STG_A_Spatially_Aware_Reinforcement_Learning_Framework_for_Refining_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Scaling the Long Video Understanding of Multimodal Large Language Models via Visual Memory Mechanism** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Scaling_the_Long_Video_Understanding_of_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Scene-VLM: Multimodal Video Scene Segmentation via Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Berman_Scene-VLM_Multimodal_Video_Scene_Segmentation_via_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **See the Forest for the Trees: Loosely Speculative Decoding via Visual-Semantic Guidance for Efficient Inference of Video LLMs** | [[paper](https://aclanthology.org/2026.acl-long.1087/)] | — |
| 2026 | EMNLP | **Seeing Before Synthesizing: VLM-Guided Transition Event Discovery for Weakly-Supervised Dense Video Captioning** | [[paper](https://aclanthology.org/2026.emnlp-main.1555/)] | — |
| 2026 | ECCV | **Sink-Token-Aware Pruning for Fine-Grained Video Understanding in Efficient Video LLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5652)] | — |
| 2026 | ECCV | **Small Vision-Language Models are Smart Compressors for Long Video Understanding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5596)] | — |
| 2026 | NeurIPS | **Spark: Path-Aware Experiential Self-Evolution for VLMs Spatiotemporal Reasoning** | [[paper](https://neurips.cc/virtual/2026/poster/151035)] | — |
| 2026 | ACL | **Sparrow: Text-Anchored Window Attention with Visual-Semantic Glimpsing for Speculative Decoding in Video LLMs** | [[paper](https://aclanthology.org/2026.acl-long.450/)] | — |
| 2026 | ACL | **Spatiotemporal Sycophancy: Negation-Based Gaslighting in Video Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.729/)] | — |
| 2026 | ICLR | **SPIKE-RL: Video-LLMs meet Bayesian Surprise** | [[paper](https://iclr.cc/virtual/2026/poster/10009599)] | — |
| 2026 | CVPR | **SPOT: Spatiotemporal Prompt Optimization for Motion-Stabilized MLLM-Guided Video Segmentation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_SPOT_Spatiotemporal_Prompt_Optimization_for_Motion-Stabilized_MLLM-Guided_Video_Segmentation_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Spotlight: Identifying and Localizing Video Generation Errors Using VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4969)] | — |
| 2026 | ICLR | **ST-SimDiff: Balancing Spatiotemporal Similarity and Difference for Efficient Video Understanding with MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008036)] | — |
| 2026 | ICML | **ST-Veto: Spatio-Temporal Token Veto for Diffusion MLLMs via Taylor Prediction and Visual Grounding** | [[paper](https://proceedings.mlr.press/v306/kim26al.html)] | — |
| 2026 | ICLR | **Steering and Rectifying Latent Representation Manifolds in Frozen Multi-modal LLMs for Video Anomaly Detection** | [[paper](https://iclr.cc/virtual/2026/poster/10007378)] | — |
| 2026 | NeurIPS | **Streaming Interventions: Can Video LLMs Correct Mistakes as They Occur?** | [[paper](https://neurips.cc/virtual/2026/poster/138994)] | — |
| 2026 | ECCV | **STVFocus: Query-guided Spatio-Temporal Visual Focusing for Video LLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5016)] | — |
| 2026 | ICLR | **SURGE: Surprise-Guided Token Reduction for Efficient Video Understanding with VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10007165)] | — |
| 2026 | ECCV | **TecoPrompt: Temporal-Conservative Prompt Learning for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5588)] | — |
| 2026 | NeurIPS | **TeMPO: Frame-Causal Token Compression for Efficient Video Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155265)] | — |
| 2026 | EMNLP | **Temporal Gains, Spatial Costs: Revisiting Video Fine-Tuning in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.114/)] | — |
| 2026 | ACL | **TemporalVLM: Video LLMs for Temporal Reasoning in Long Videos** | [[paper](https://aclanthology.org/2026.findings-acl.70/)] | — |
| 2026 | CVPR | **TempR1: Improving Temporal Understanding of MLLMs via Temporal-Aware Multi-Task Reinforcement Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_TempR1_Improving_Temporal_Understanding_of_MLLMs_via_Temporal-Aware_Multi-Task_Reinforcement_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **The VLM as Sensor: Bayesian Active Search for Long Video Understanding** | [[paper](https://neurips.cc/virtual/2026/poster/153414)] | — |
| 2026 | ECCV | **Think While Watching: Online Streaming Segment-Level Memory for Multi-Turn Video Reasoning in Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3721)] | — |
| 2026 | CVPR | **Think-as-You-See: Streaming Chain-of-Thought Reasoning for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Think-as-You-See_Streaming_Chain-of-Thought_Reasoning_for_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Thinking in Dynamics: How Multimodal Large Language Models Perceive, Track, and Reason Dynamics in Physical 4D World** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_Thinking_in_Dynamics_How_Multimodal_Large_Language_Models_Perceive_Track_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Threading Keyframe with Narratives: MLLMs as Strong Long Video Comprehenders** | [[paper](https://iclr.cc/virtual/2026/poster/10007731)] | — |
| 2026 | CVPR | **TimeLens: Rethinking Video Temporal Grounding with Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_TimeLens_Rethinking_Video_Temporal_Grounding_with_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **TimeViper: A Hybrid Mamba-Transformer Vision-Language Model for Efficient Long Video Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_TimeViper_A_Hybrid_Mamba-Transformer_Vision-Language_Model_for_Efficient_Long_Video_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Training-free Focus-Ambient Retention for Memory-Efficient Video Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/154583)] | — |
| 2026 | CVPR | **Unified Spatiotemporal Token Compression for Video-LLMs at Ultra-Low Retention** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Du_Unified_Spatiotemporal_Token_Compression_for_Video-LLMs_at_Ultra-Low_Retention_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **V-CAST: Video Curvature-Aware Spatio-Temporal Pruning for Efficient Video Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155578)] | — |
| 2026 | ICML | **VENOMREC: Cross-Modal Interactive Poisoning for Targeted Promotion in Multimodal LLM Recommender Systems** | [[paper](https://proceedings.mlr.press/v306/guan26b.html)] | — |
| 2026 | ICLR | **Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction–Reasoning Synergy** | [[paper](https://iclr.cc/virtual/2026/poster/10007723)] | — |
| 2026 | ECCV | **Video-Holmes: Can MLLM Think like Holmes for Complex Video Reasoning?** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4209)] | — |
| 2026 | ECCV | **Video-HolmesV2: Can MLLMs Reason with Spatio-Temporal Audio-Visual Evidence in Long Videos?** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4938)] | — |
| 2026 | CVPR | **Video-Only ToM: Enhancing Theory of Mind in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Video-Only_ToM_Enhancing_Theory_of_Mind_in_Multimodal_Large_Language_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Video-OPD: Efficient Post-Training of Multimodal Large Language Models for Temporal Video Grounding via On-Policy Distillation** | [[paper](https://proceedings.mlr.press/v306/li26im.html)] | — |
| 2026 | ICML | **VideoLoom: A Video Large Language Model for Joint Spatial-Temporal Understanding** | [[paper](https://proceedings.mlr.press/v306/shi26z.html)] | — |
| 2026 | ICLR | **VideoReasonBench: Can MLLMs Perform Vision-Centric Complex Video Reasoning?** | [[paper](https://iclr.cc/virtual/2026/poster/10011839)] | — |
| 2026 | NeurIPS | **VideoSleuth: A Narrative-Centric Agentic System based on Video-Audio Native MLLM for Long-Form Video Understanding** | [[paper](https://neurips.cc/virtual/2026/poster/149002)] [[code](https://github.com/SoftEgLi/VideoSleuth)] | — |
| 2026 | NeurIPS | **VideoSTF: Stress-Testing Output Repetition in Video Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/152442)] | — |
| 2026 | ICLR | **VidGuard-R1: AI-Generated Video Detection and Explanation via Reasoning MLLMs and RL** | [[paper](https://iclr.cc/virtual/2026/poster/10008143)] | — |
| 2026 | NeurIPS | **VidVec: Unlocking Video MLLM Embeddings for Video-Text Retrieval** | [[paper](https://neurips.cc/virtual/2026/poster/153091)] | — |
| 2026 | ACL | **ViLL-E: Video LLM Embeddings for Retrieval** | [[paper](https://aclanthology.org/2026.acl-long.2003/)] | — |
| 2026 | ACL | **Vista-LLM: Decoupled Query-Guided Visual Token Pruning for Efficient Long-Video Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.601/)] | — |
| 2026 | CVPR | **VIVA: VLM-Guided Instruction-Based Video Editing with Reward Optimization** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cong_VIVA_VLM-Guided_Instruction-Based_Video_Editing_with_Reward_Optimization_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **VMD-FACT: A New Video Dataset and MLLM-based method for Detecting Realistic AI-Generated Video Misinformation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_VMD-FACT_A_New_Video_Dataset_and_MLLM-based_method_for_Detecting_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Why Do Vision Language Models Struggle To Recognize Human Emotions?** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5341)] | — |
| 2025 | CVPR | **4D LangSplat: 4D Language Gaussian Splatting via Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_4D_LangSplat_4D_Language_Gaussian_Splatting_via_Multimodal_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Anatomy of a Feeling: Narrating Embodied Emotions via Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1276/)] | — |
| 2025 | ICCV | **Bidirectional Likelihood Estimation with Multi-Modal Large Language Models for Text-Video Retrieval** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ko_Bidirectional_Likelihood_Estimation_with_Multi-Modal_Large_Language_Models_for_Text-Video_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **BOLT: Boost Large Vision-Language Model Without Training for Long-form Video Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_BOLT_Boost_Large_Vision-Language_Model_Without_Training_for_Long-form_Video_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **BQA: Body Language Question Answering Dataset for Video Large Language Models** | [[paper](https://aclanthology.org/2025.acl-short.10/)] | — |
| 2025 | ICLR | **Can Video LLMs Refuse to Answer? Alignment for Answerability in Video Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/29769)] | — |
| 2025 | ICML | **Catch Your Emotion: Sharpening Emotion Perception in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/fang25h.html)] | — |
| 2025 | EMNLP | **D-CoDe: Scaling Image-Pretrained VLMs to Video via Dynamic Compression and Question Decomposition** | [[paper](https://aclanthology.org/2025.emnlp-main.597/)] | — |
| 2025 | ACL | **Detecting and Mitigating Challenges in Zero-Shot Video Summarization with Video LLMs** | [[paper](https://aclanthology.org/2025.findings-acl.16/)] | — |
| 2025 | ICCV | **DisCo: Towards Distinct and Coherent Visual Encapsulation in Video MLLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhao_DisCo_Towards_Distinct_and_Coherent_Visual_Encapsulation_in_Video_MLLMs_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Dispider: Enabling Video LLMs with Active Real-Time Interaction via Disentangled Perception, Decision, and Reaction** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Qian_Dispider_Enabling_Video_LLMs_with_Active_Real-Time_Interaction_via_Disentangled_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **DisTime: Distribution-based Time Representation for Video Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zeng_DisTime_Distribution-based_Time_Representation_for_Video_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Does Your Vision-Language Model Get Lost in the Long Video Sampling Dilemma?** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Qu_Does_Your_Vision-Language_Model_Get_Lost_in_the_Long_Video_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **DyCoke: Dynamic Compression of Tokens for Fast Video Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tao_DyCoke_Dynamic_Compression_of_Tokens_for_Fast_Video_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Dynamic Group Detection using VLM-augmented Temporal Groupness Graph** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yokoyama_Dynamic_Group_Detection_using_VLM-augmented_Temporal_Groupness_Graph_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Dynamic-VLM: Simple Dynamic Visual Token Compression for VideoLLM** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Dynamic-VLM_Simple_Dynamic_Visual_Token_Compression_for_VideoLLM_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Efficient Motion-Aware Video MLLM** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_Efficient_Motion-Aware_Video_MLLM_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/77bb01a5272cd3cc89c79f74b232f0fc-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Enhancing Video-LLM Reasoning via Agent-of-Thoughts Distillation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Shi_Enhancing_Video-LLM_Reasoning_via_Agent-of-Thoughts_Distillation_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Enrich and Detect: Video Temporal Grounding with Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Pramanick_Enrich_and_Detect_Video_Temporal_Grounding_with_Multimodal_LLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Ex-VAD: Explainable Fine-grained Video Anomaly Detection Based on Visual-Language Models** | [[paper](https://proceedings.mlr.press/v267/huang25ad.html)] | — |
| 2025 | ICLR | **Exploring the Design Space of Visual Context Representation in Video MLLMs** | [[paper](https://iclr.cc/virtual/2025/poster/29477)] | — |
| 2025 | NeurIPS | **Eyes Wide Open: Ego Proactive Video-LLM for Streaming Video** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/141304a37d59ec7f116f3535f1b74bde-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **FakeSV-VLM: Taming VLM for Detecting Fake Short-Video News via Progressive Mixture-Of-Experts Adapter** | [[paper](https://aclanthology.org/2025.findings-emnlp.257/)] | — |
| 2025 | NeurIPS | **FastVID: Dynamic Density Pruning for Fast Video Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b2e63e36c57e153b9015fece2352a9f9-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Frame-Voyager: Learning to Query Frames for Video Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30004)] | — |
| 2025 | ICCV | **Free-MoRef: Instantly Multiplexing Context Perception Capabilities of Video-MLLMs within Single Inference** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Free-MoRef_Instantly_Multiplexing_Context_Perception_Capabilities_of_Video-MLLMs_within_Single_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **GLIMPSE: Do Large Vision-Language Models Truly Think With Videos or Just Glimpse at Them?** | [[paper](https://aclanthology.org/2025.emnlp-main.1415/)] | — |
| 2025 | EMNLP | **Grounded-VideoLLM: Sharpening Fine-grained Temporal Grounding in Video Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.50/)] | — |
| 2025 | NeurIPS | **HMVLM:Human Motion-Vision-Language Model via MoE LoRA** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8cb564df771e9eacbfe9d72bd46a24a9-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **HoliTom: Holistic Token Merging for Fast Video Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c573258c38d0a3919d8c1364053c45df-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **HVGuard: Utilizing Multimodal Large Language Models for Hateful Video Detection** | [[paper](https://aclanthology.org/2025.emnlp-main.456/)] | — |
| 2025 | NeurIPS | **Improve Temporal Reasoning in Multimodal Large Language Models via Video Contrastive Decoding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ea6d17af54f827336fc8fed27ca0319d-Abstract-Conference.html)] | — |
| 2025 | ACL | **Inference Compute-Optimal Video Vision Language Models** | [[paper](https://aclanthology.org/2025.acl-long.117/)] | — |
| 2025 | NeurIPS | **JavisGPT: A Unified Multi-modal LLM for Sounding-Video Comprehension and Generation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d1422213c9f2bdd5178b77d166fba86a-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Keyframe-oriented Vision Token Pruning: Enhancing Efficiency of Large Vision Language Models on Long-Form Video Processing** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Keyframe-oriented_Vision_Token_Pruning_Enhancing_Efficiency_of_Large_Vision_Language_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Learning Beyond Still Frames: Scaling Vision-Language Models with Video** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Learning_Beyond_Still_Frames_Scaling_Vision-Language_Models_with_Video_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Learning from Videos for 3D World: Enhancing MLLMs with 3D Vision Geometry Priors** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1d8dc55c1f6cf124af840ce1d92d1896-Abstract-Conference.html)] | — |
| 2025 | CVPR | **LiveCC: Learning Video LLM with Streaming Speech Transcription at Scale** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_LiveCC_Learning_Video_LLM_with_Streaming_Speech_Transcription_at_Scale_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **LLaVA-ST: A Multimodal Large Language Model for Fine-Grained Spatial-Temporal Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_LLaVA-ST_A_Multimodal_Large_Language_Model_for_Fine-Grained_Spatial-Temporal_Understanding_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **LongVILA: Scaling Long-Context Visual Language Models for Long Videos** | [[paper](https://iclr.cc/virtual/2025/poster/27865)] | — |
| 2025 | ICCV | **LVAgent: Long Video Understanding by Multi-Round Dynamical Collaboration of MLLM Agents** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_LVAgent_Long_Video_Understanding_by_Multi-Round_Dynamical_Collaboration_of_MLLM_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **MDP3: A Training-free Approach for List-wise Frame Selection in Video-LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Sun_MDP3_A_Training-free_Approach_for_List-wise_Frame_Selection_in_Video-LLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **MMEgo: Towards Building Egocentric Multimodal LLMs for Video QA** | [[paper](https://iclr.cc/virtual/2025/poster/30907)] | — |
| 2025 | ICML | **Modularized Self-Reflected Video Reasoner for Multimodal LLM with Application to Video Question Answering** | [[paper](https://proceedings.mlr.press/v267/song25g.html)] | — |
| 2025 | ICCV | **Multi-Granular Spatio-Temporal Token Merging for Training-Free Acceleration of Video LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Hyun_Multi-Granular_Spatio-Temporal_Token_Merging_for_Training-Free_Acceleration_of_Video_LLMs_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **On the Consistency of Video Large Language Models in Temporal Comprehension** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_On_the_Consistency_of_Video_Large_Language_Models_in_Temporal_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Open-ended Hierarchical Streaming Video Understanding with Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Kang_Open-ended_Hierarchical_Streaming_Video_Understanding_with_Vision_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Oryx MLLM: On-Demand Spatial-Temporal Understanding at Arbitrary Resolution** | [[paper](https://iclr.cc/virtual/2025/poster/29834)] | — |
| 2025 | CVPR | **OVO-Bench: How Far is Your Video-LLMs from Real-World Online Video Understanding?** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Niu_OVO-Bench_How_Far_is_Your_Video-LLMs_from_Real-World_Online_Video_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **PAVE: Patching and Adapting Video Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_PAVE_Patching_and_Adapting_Video_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **PruneVid: Visual Token Pruning for Efficient Video Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.1024/)] | — |
| 2025 | ICCV | **Q-Frame: Query-aware Frame Selection and Multi-Resolution Adaptation for Video-LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Q-Frame_Query-aware_Frame_Selection_and_Multi-Resolution_Adaptation_for_Video-LLMs_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Recurrent Attention-based Token Selection for Efficient Streaming Video-LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d4857f724cc1af4c8f1e18032426aa2e-Abstract-Conference.html)] | — |
| 2025 | CVPR | **ReVisionLLM: Recursive Vision-Language Model for Temporal Grounding in Hour-Long Videos** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hannan_ReVisionLLM_Recursive_Vision-Language_Model_for_Temporal_Grounding_in_Hour-Long_Videos_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **ROVER: Recursive Reasoning Over Videos with Vision-Language Models for Embodied Tasks** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cdb1f1b572b616042f01b57fd13db878-Abstract-Conference.html)] | — |
| 2025 | CVPR | **S4-Driver: Scalable Self-Supervised Driving Multimodal Large Language Model with Spatio-Temporal Visual Representation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xie_S4-Driver_Scalable_Self-Supervised_Driving_Multimodal_Large_Language_Model_with_Spatio-Temporal_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Seeing is Believing: Emotion-Aware Audio-Visual Language Modeling for Expressive Speech Generation** | [[paper](https://aclanthology.org/2025.findings-emnlp.140/)] | — |
| 2025 | ICLR | **Semantic Temporal Abstraction via Vision-Language Model Guidance for Efficient Reinforcement Learning** | [[paper](https://iclr.cc/virtual/2025/poster/27665)] | — |
| 2025 | CVPR | **Seq2Time: Sequential Knowledge Transfer for Video LLM Temporal Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Deng_Seq2Time_Sequential_Knowledge_Transfer_for_Video_LLM_Temporal_Grounding_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **SF2T: Self-supervised Fragment Finetuning of Video-LLMs for Fine-Grained Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hu_SF2T_Self-supervised_Fragment_Finetuning_of_Video-LLMs_for_Fine-Grained_Understanding_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Sharper and Faster mean Better: Towards More Efficient Vision-Language Model for Hour-scale Long Video Understanding** | [[paper](https://aclanthology.org/2025.acl-long.222/)] | — |
| 2025 | EMNLP | **SpecVLM: Enhancing Speculative Decoding of Video LLMs via Verifier-Guided Token Pruning** | [[paper](https://aclanthology.org/2025.emnlp-main.366/)] | — |
| 2025 | CVPR | **STEP: Enhancing Video-LLMs' Compositional Reasoning by Spatio-Temporal Graph-guided Self-Training** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Qiu_STEP_Enhancing_Video-LLMs_Compositional_Reasoning_by_Spatio-Temporal_Graph-guided_Self-Training_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_STI-Bench_Are_MLLMs_Ready_for_Precise_Spatial-Temporal_World_Understanding_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **StreamBridge: Turning Your Offline Video Large Language Model into a Proactive Streaming Assistant** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bf6939f9058a391c47014731b2486e2a-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **TempSamp-R1: Effective Temporal Sampling with Reinforcement Fine-Tuning for Video LLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/39da069a3e1baa8139b62d6603d37979-Abstract-Conference.html)] | — |
| 2025 | ICLR | **TEOChat: A Large Vision-Language Assistant for Temporal Earth Observation Data** | [[paper](https://iclr.cc/virtual/2025/poster/28289)] | — |
| 2025 | NeurIPS | **Time-R1: Post-Training Large Vision Language Model for Temporal Video Grounding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7801b29c93b599b8d0c44138596bdeed-Abstract-Conference.html)] | — |
| 2025 | ICCV | **TimeExpert: An Expert-Guided Video LLM for Video Temporal Grounding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_TimeExpert_An_Expert-Guided_Video_LLM_for_Video_Temporal_Grounding_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **TimeSuite: Improving MLLMs for Long Video Understanding via Grounded Tuning** | [[paper](https://iclr.cc/virtual/2025/poster/28421)] | — |
| 2025 | ICLR | **TRACE: Temporal Grounding Video LLM via Causal Event Modeling** | [[paper](https://iclr.cc/virtual/2025/poster/31224)] | — |
| 2025 | ICCV | **Training-free Generation of Temporally Consistent Rewards from VLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhao_Training-free_Generation_of_Temporally_Consistent_Rewards_from_VLMs_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Unhackable Temporal Reward for Scalable Video MLLMs** | [[paper](https://iclr.cc/virtual/2025/poster/30267)] | — |
| 2025 | NeurIPS | **Universal Video Temporal Grounding with Generative Multi-modal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5d2e24df9cfaad3189833b819c40b392-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Unleashing the Potential of Multimodal LLMs for Zero-Shot Spatio-Temporal Video Grounding** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/20bc215c474ed38d70d0ec246c3d6361-Abstract-Conference.html)] | — |
| 2025 | CVPR | **V-Stylist: Video Stylization via Collaboration and Reflection of MLLM Agents** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yue_V-Stylist_Video_Stylization_via_Collaboration_and_Reflection_of_MLLM_Agents_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **VidComposition: Can MLLMs Analyze Compositions in Compiled Videos?** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tang_VidComposition_Can_MLLMs_Analyze_Compositions_in_Compiled_Videos_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Video Compression Commander: Plug-and-Play Inference Acceleration for Video Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.98/)] | — |
| 2025 | NeurIPS | **Video-R1: Reinforcing Video Reasoning in MLLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8eb3976840e08b80dda9667562574246-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Video-XL: Extra-Long Vision Language Model for Hour-Scale Video Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Shu_Video-XL_Extra-Long_Vision_Language_Model_for_Hour-Scale_Video_Understanding_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **VideoPASTA: 7K Preference Pairs That Matter for Video-LLM Alignment** | [[paper](https://aclanthology.org/2025.emnlp-main.1647/)] | — |
| 2025 | CVPR | **VideoRefer Suite: Advancing Spatial-Temporal Object Understanding with Video LLM** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yuan_VideoRefer_Suite_Advancing_Spatial-Temporal_Object_Understanding_with_Video_LLM_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **VideoRFT: Incentivizing Video Reasoning Capability in MLLMs via Reinforced Fine-Tuning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/06b71ad997f7e3e4b2e2f2ea12e5a759-Abstract-Conference.html)] | — |
| 2025 | ICCV | **VLM4D: Towards Spatiotemporal Awareness in Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_VLM4D_Towards_Spatiotemporal_Awareness_in_Vision_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **VQAGuider: Guiding Multimodal Large Language Models to Answer Complex Video Questions** | [[paper](https://aclanthology.org/2025.acl-long.385/)] | — |
| 2025 | NeurIPS | **VQToken: Neural Discrete Token Representation Learning for Extreme Token Reduction in Video Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2f4d6f8e0f4f543db12260696b2a3551-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **VRoPE: Rotary Position Embedding for Video Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.731/)] | — |
| 2024 | EMNLP | **Efficient Temporal Extrapolation of Multimodal Large Language Models with Temporal Grounding Bridge** | [[paper](https://aclanthology.org/2024.emnlp-main.556/)] | — |
| 2024 | EMNLP | **Eliciting In-Context Learning in Vision-Language Models for Videos Through Curated Data Distributional Properties** | [[paper](https://aclanthology.org/2024.emnlp-main.1137/)] | — |
| 2024 | ECCV | **Elysium: Exploring Object-level Perception in Videos through Semantic Integration Using MLLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1089)] | — |
| 2024 | EMNLP | **Enhancing Temporal Modeling of Video LLMs via Time Gating** | [[paper](https://aclanthology.org/2024.findings-emnlp.162/)] | — |
| 2024 | ECCV | **FreeMotion: MoCap-Free Human Motion Synthesis with Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1395)] | — |
| 2024 | CVPR | **MovieChat: From Dense Token to Sparse Memory for Long Video Understanding** | [[paper](https://arxiv.org/abs/2307.16449)] [[code](https://github.com/rese1f/MovieChat)] | Shanghai Jiao Tong University |
| 2024 | ECCV | **Training A Small Emotional Vision Language Model for Visual Art Comprehension** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1499)] | — |
| 2024 | ACL | **VideoChatGPT: Towards Detailed Video Understanding via Large Vision and Language Models** | [[paper](https://arxiv.org/abs/2306.05424)] [[code](https://github.com/mbzuai-oryx/Video-ChatGPT)] | MBZUAI |
| 2023 | EMNLP | **Video-LLaVA: Learning United Visual Representation by Alignment Before Projection** | [[paper](https://arxiv.org/abs/2311.10122)] [[code](https://github.com/PKU-YuanGroup/Video-LLaVA)] | Peking University |
| 2021 | ICCV | **Frozen in Time: A Joint Video and Image Encoder for End-to-End Retrieval** | [[paper](https://arxiv.org/abs/2104.00650)] [[code](https://github.com/m-bain/frozen-in-time)] | University of Bath |
| 2021 | EMNLP | **VideoCLIP: Contrastive Pre-training for Zero-shot Video-Text Understanding** | [[paper](https://arxiv.org/abs/2109.14084)] [[code](https://github.com/pytorch/fairseq/tree/main/examples/MMPT)] | Facebook AI Research |
| 2021 | NeurIPS | **VIOLET: End-to-End Video-Language Transformers With Masked Visual-token Modeling** | [[paper](https://arxiv.org/abs/2111.12681)] [[code](https://github.com/tsujuifu/pytorch_violet)] | Microsoft Research Asia |

### Hallucination Mitigation and Faithfulness
_(149 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | ECCV | **ADAPT: Attention Dynamics Alignment with Preference Tuning for Faithful MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5033)] | — |
| 2026 | ICML | **Adaptive Residual-Update Steering for Low-Overhead Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zou26e.html)] | — |
| 2026 | ACL | **AHEAD: Attention Head Energy-Aware Dynamics for Hallucination Mitigation in MLLMs** | [[paper](https://aclanthology.org/2026.findings-acl.425/)] | — |
| 2026 | ECCV | **Anatomy of a Lie: A Multi-Stage Diagnostic Framework for Tracing Hallucinations in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4828)] | — |
| 2026 | ICML | **Anchor-Final Self-Supervision Drives Hallucination-Aware Optimization in Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/liu26ff.html)] | — |
| 2026 | ACL | **Benchmarking Deflection and Hallucination in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1307/)] | — |
| 2026 | ICML | **Beyond Blind Noising: Disentangled Visual Rectification for Hallucination Mitigation in MLLMs** | [[paper](https://proceedings.mlr.press/v306/chen26dz.html)] | — |
| 2026 | EMNLP | **Beyond Superficial Unlearning: Sharpness-Aware Robust Erasure of Hallucinations in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.2352/)] | — |
| 2026 | EMNLP | **Can Your Agent Read the Source Faithfully? Benchmarking MLLM Agents on Source-Grounded Multimodal Retrieval** | [[paper](https://aclanthology.org/2026.emnlp-main.1855/)] | — |
| 2026 | ICML | **Capturing Gaze Shifts for Guidance: Cross-Modal Fusion Enhancement for VLM Hallucination Mitigation** | [[paper](https://proceedings.mlr.press/v306/qi26m.html)] | — |
| 2026 | ACL | **CCD: Mitigating Hallucinations in Radiology MLLMs via Clinical Contrastive Decoding** | [[paper](https://aclanthology.org/2026.findings-acl.1755/)] | — |
| 2026 | EMNLP | **ClinHallu: A Benchmark for Diagnosing Stage-Wise Hallucinations in Medical MLLM Reasoning** | [[paper](https://aclanthology.org/2026.emnlp-main.247/)] | — |
| 2026 | ECCV | **Context Blindness in DPO: Mitigating Object Hallucination in MLLMs via Context-Calibrated Preference Optimization** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5807)] | — |
| 2026 | CVPR | **COPO: Causal-Oriented Policy Optimization for Hallucinations of MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Guo_COPO_Causal-Oriented_Policy_Optimization_for_Hallucinations_of_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Correction Space Steering for Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/150994)] | — |
| 2026 | EMNLP | **Correlation-Flip Visual Injection for Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1161/)] | — |
| 2026 | NeurIPS | **Cross-Layer Evolution Graph Learning for Fine-grained VLM Hallucination Detection** | [[paper](https://neurips.cc/virtual/2026/poster/150184)] | — |
| 2026 | ACL | **Distorted or Fabricated? A Survey on Hallucination in Video LLMs** | [[paper](https://aclanthology.org/2026.findings-acl.1325/)] | — |
| 2026 | ACL | **DiVE: Decoupling Intra-layer Visual Evidence for Mitigating Hallucinations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1742/)] | — |
| 2026 | ECCV | **Do Not Leave a Gap: Hallucination-Free Object Concealment in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5662)] | — |
| 2026 | NeurIPS | **Do Robust LVLMs Hallucinate More? Uncovering Robustness-Induced Hallucination in Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153848)] | — |
| 2026 | ICML | **DOUBT: Decoupled Object-level Understanding and Bridging via vMF-based Trustworthiness for Hallucination Detection in MLLMs** | [[paper](https://proceedings.mlr.press/v306/chen26dl.html)] | — |
| 2026 | NeurIPS | **Dual-Pathway Circuits of Object Hallucination in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/154151)] | — |
| 2026 | ICLR | **Dynamic Multimodal Activation Steering for Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008863)] | — |
| 2026 | ICLR | **EmotionHallucer: Evaluating Emotion Hallucinations in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008678)] | — |
| 2026 | CVPR | **Envision, Attend, Then Respond: Counterfactual Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_Envision_Attend_Then_Respond_Counterfactual_Hallucination_Mitigation_in_Large_Vision-Language_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Faithful-First Reasoning, Planning, and Acting for Multimodal LLMs** | [[paper](https://aclanthology.org/2026.findings-acl.336/)] | — |
| 2026 | CVPR | **FINER: MLLMs Hallucinate under Fine-grained Negative Queries** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiao_FINER_MLLMs_Hallucinate_under_Fine-grained_Negative_Queries_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Focus Matters: Attention-Value Dynamics for Efficient Hallucination Mitigation in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/155092)] | — |
| 2026 | ICLR | **FREAK: A Fine-grained Hallucination Evaluation Benchmark for Advanced MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008877)] | — |
| 2026 | ICLR | **GHOST: Hallucination-Inducing Image Generation for Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008271)] | — |
| 2026 | ICLR | **Hallucination-aware Intermediate Representation Edit in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10006839)] | — |
| 2026 | ICML | **HaloProbe: Bayesian Detection and Mitigation of Object Hallucinations in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zohrabi26a.html)] | — |
| 2026 | ECCV | **HIVE: Understanding Post Hallucination Reasoning in Vision Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4116)] | — |
| 2026 | ICLR | **Imitating the Truth: Attention-aware Truth-Guided Enhancement for Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008189)] | — |
| 2026 | ACL | **INFACT: A Diagnostic Benchmark for Induced Faithfulness and Factuality Hallucinations in Video-LLMs** | [[paper](https://aclanthology.org/2026.acl-long.2062/)] | — |
| 2026 | ICML | **Instruction Lens Score: Your Instruction Contributes a Powerful Object Hallucination Detector for Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/lai26e.html)] | — |
| 2026 | CVPR | **KVSmooth: Mitigating Hallucination in Multi-modal Large Language Models through Key-Value Smoothing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_KVSmooth_Mitigating_Hallucination_in_Multi-modal_Large_Language_Models_through_Key-Value_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Latent Attention Denoising: A Training-Free Energy-Based Framework for Mitigating Hallucinations in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1327/)] | — |
| 2026 | ICML | **Learning to Decode Against Compositional Hallucination in Video Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/xing26h.html)] | — |
| 2026 | ECCV | **Learning to Mask: Cross-Modal Noise Modulation for Hallucination Mitigation in Multi-modal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5722)] | — |
| 2026 | ICLR | **Look Carefully: Adaptive Visual Reinforcements in Multimodal Large Language Models for Hallucination Mitigation** | [[paper](https://iclr.cc/virtual/2026/poster/10010104)] | — |
| 2026 | ICML | **MEDA: Medical-Oriented Activation Editing for Hallucination Mitigation in Medical Large Vision-Language Model** | [[paper](https://proceedings.mlr.press/v306/wang26fr.html)] | — |
| 2026 | ICLR | **Mitigating Hallucination in Vision-Language Model with Depth and Spatial-aware Key-Value Refinement** | [[paper](https://iclr.cc/virtual/2026/poster/10010615)] | — |
| 2026 | EMNLP | **Mitigating Hallucination in Vision-Language Models through Barrier-Regulated Adaptive Closed-form Steering** | [[paper](https://aclanthology.org/2026.emnlp-main.1662/)] | — |
| 2026 | ICML | **Mitigating Hallucinations in Large Vision-Language Models via Causal Route Gating** | [[paper](https://proceedings.mlr.press/v306/cheng26d.html)] | — |
| 2026 | ACL | **Mitigating Hallucinations in Large Vision-Language Models without Performance Degradation** | [[paper](https://aclanthology.org/2026.acl-long.89/)] | — |
| 2026 | ACL | **Mitigating Hallucinations in VLMs: Enhancing Visual Attention via Head-Wise Perturbation** | [[paper](https://aclanthology.org/2026.findings-acl.1016/)] | — |
| 2026 | NeurIPS | **Mitigating Object Hallucination in Large Vision-Language Models via False Discovery Controlled Visual Data Splitting** | [[paper](https://neurips.cc/virtual/2026/poster/150874)] | — |
| 2026 | EMNLP | **Mitigating Object Hallucination in MLLMs with Global-to-Local Visual Attention Correction** | [[paper](https://aclanthology.org/2026.emnlp-main.2272/)] | — |
| 2026 | ICML | **Mitigating Visual Hallucinations via Semantic Curriculum Preference Optimization in MLLMs** | [[paper](https://proceedings.mlr.press/v306/li26ie.html)] | — |
| 2026 | ECCV | **Mixture of Specialized Vision Experts: Unlocking Complementary Visual Insights for Faithful MLLM Reasoning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4465)] | — |
| 2026 | NeurIPS | **MMLongCite: A Benchmark for Evaluating Faithfulness of Long-Context Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139310)] | — |
| 2026 | NeurIPS | **Object Hallucination Mitigation in Large Vision-Language Models via Self-Vision Dual Masking and Uncertainty-Triggered Assembly** | [[paper](https://neurips.cc/virtual/2026/poster/150191)] | — |
| 2026 | EMNLP | **Object Presence Is Not Relation Evidence: Relation-Grounded Faithful Reasoning for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1418/)] | — |
| 2026 | ACL | **Once Correct, Still Wrong: Counterfactual Hallucination in Multilingual Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.234/)] | — |
| 2026 | EMNLP | **Perceive, Localize, Reflect: Evidence-Anchored Multi-Agent Debate for MLLM Hallucination Mitigation** | [[paper](https://aclanthology.org/2026.emnlp-main.1597/)] | — |
| 2026 | CVPR | **Prefill-Time Intervention for Mitigating Hallucination in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Prefill-Time_Intervention_for_Mitigating_Hallucination_in_Large_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **PVFH-Bench: Benchmarking Premise-Induced Visual Fixation Hallucinations in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.251/)] | — |
| 2026 | CVPR | **Residual Decoding: Mitigating Hallucinations in Large Vision-Language Models via History-Aware Residual Guidance** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Residual_Decoding_Mitigating_Hallucinations_in_Large_Vision-Language_Models_via_History-Aware_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Revealing Multi-View Hallucination in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1181/)] | — |
| 2026 | ICML | **REVIS: Sparse Latent Steering to Mitigate Object Hallucination in Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wu26at.html)] | — |
| 2026 | ICML | **RLSF-V: Mitigating Hallucinations in MLLMs via Fuzzy Semantic Self-Feedback** | [[paper](https://proceedings.mlr.press/v306/he26ap.html)] | — |
| 2026 | NeurIPS | **Robustness of Internal Signals for Hallucination Detection in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139199)] | — |
| 2026 | EMNLP | **RVSD: Retrieval Vision Sparse Decoding for Mitigating Visual Hallucinations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2009/)] | — |
| 2026 | CVPR | **SEASON: Mitigating Temporal Hallucination in Video Large Language Models via Self-Diagnostic Contrastive Decoding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SEASON_Mitigating_Temporal_Hallucination_in_Video_Large_Language_Models_via_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **SPD-Faith Bench: Diagnosing and Improving Faithfulness in Chain-of-Thought for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.995/)] | — |
| 2026 | ACL | **Spotlight and Shadow: Attention-Guided Dual-Anchor Introspective Decoding for MLLM Hallucination Mitigation** | [[paper](https://aclanthology.org/2026.findings-acl.646/)] | — |
| 2026 | EMNLP | **Target-Binding Hallucination: A Position-Controlled Diagnostic for Multimodal LLMs in Multi-Image Contexts** | [[paper](https://aclanthology.org/2026.emnlp-main.691/)] | — |
| 2026 | ECCV | **TARS: MinMax Token-Adaptive Preference Strategy for Hallucination Reduction in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4204)] | — |
| 2026 | CVPR | **Tell Model Where to Look: Mitigating Hallucinations in MLLMs by Vision-Guided Attention** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_Tell_Model_Where_to_Look_Mitigating_Hallucinations_in_MLLMs_by_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Through the Magnifying Glass: Adaptive Perception Magnification for Hallucination-Free VLM Decoding** | [[paper](https://aclanthology.org/2026.acl-long.2059/)] | — |
| 2026 | ICLR | **Towards Faithful Reasoning in Remote Sensing: A Perceptually-Grounded GeoSpatial Chain-of-Thought for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007698)] | — |
| 2026 | ACL | **Towards Mitigating Hallucinations in Large Vision-Language Models by Refining Textual Embeddings** | [[paper](https://aclanthology.org/2026.findings-acl.2086/)] | — |
| 2026 | ACL | **VIB-Probe: Detecting and Mitigating Hallucinations in Vision-Language Models via Variational Information Bottleneck** | [[paper](https://aclanthology.org/2026.acl-long.1078/)] | — |
| 2026 | NeurIPS | **VidHalluDoctor: Learning Video Differences to Mitigate Hallucinations in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153093)] | — |
| 2026 | ACL | **Vision-Language Introspection: Mitigating Overconfident Hallucinations in MLLMs via Interpretable Bi-Causal Steering** | [[paper](https://aclanthology.org/2026.acl-long.1784/)] | — |
| 2026 | EMNLP | **Visual Attention Faithfulness in Vision-Language Models is Heterogeneous** | [[paper](https://aclanthology.org/2026.emnlp-main.1155/)] | — |
| 2026 | NeurIPS | **Where Are MLLMs Looking When They Hallucinate? Mitigating Visual Hallucination via Gaze Steering** | [[paper](https://neurips.cc/virtual/2026/poster/148425)] | — |
| 2026 | EMNLP | **Where Hallucinations Live: A Cross-Architecture Circuit in VQ-Tokenized Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2005/)] | — |
| 2026 | EMNLP | **YARD: Y-Architecture Register Decoding for Efficient Hallucination Mitigation in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.298/)] | — |
| 2025 | ACL | **Activation Steering Decoding: Mitigating Hallucination in Large Vision-Language Models through Bidirectional Hidden State Intervention** | [[paper](https://aclanthology.org/2025.acl-long.634/)] | — |
| 2025 | ICCV | **ARGUS: Hallucination and Omission Evaluation in Video-LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Rawal_ARGUS_Hallucination_and_Omission_Evaluation_in_Video-LLMs_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Can Large Vision-Language Models Correct Semantic Grounding Errors By Themselves?** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liao_Can_Large_Vision-Language_Models_Correct_Semantic_Grounding_Errors_By_Themselves_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Can We Trust AI Doctors? A Survey of Medical Hallucination in Large Language and Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.350/)] | — |
| 2025 | ACL | **CLAIM: Mitigating Multilingual Object Hallucination in Large Vision-Language Models with Cross-Lingual Attention Intervention** | [[paper](https://aclanthology.org/2025.acl-long.640/)] | — |
| 2025 | ICLR | **DAMO: Decoding by Accumulating Activations Momentum for Mitigating Hallucinations in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30108)] | — |
| 2025 | ICCV | **DASH: Detection and Assessment of Systematic Hallucinations of VLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Augustin_DASH_Detection_and_Assessment_of_Systematic_Hallucinations_of_VLMs_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Decoupling Contrastive Decoding: Robust Hallucination Mitigation in Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f39cc9110544a067f024c1fb8b396128-Abstract-Conference.html)] | — |
| 2025 | CVPR | **Devils in Middle Layers of Large Vision-Language Models: Interpreting, Detecting and Mitigating Object Hallucinations via Attention Lens** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Jiang_Devils_in_Middle_Layers_of_Large_Vision-Language_Models_Interpreting_Detecting_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Diving into Mitigating Hallucinations from a Vision Perspective for Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.936/)] | — |
| 2025 | NeurIPS | **Dual-Stage Value-Guided Inference with Margin-Based Reward Adjustment for Fast and Faithful VLM Captioning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/108e367a09120be69cf4fdd92779ea40-Abstract-Conference.html)] | — |
| 2025 | ACL | **FIHA: Automated Fine-grained Hallucinations Evaluations in Large Vision Language Models with Davidson Scene Graphs** | [[paper](https://aclanthology.org/2025.findings-acl.622/)] | — |
| 2025 | ICCV | **Fuzzy Contrastive Decoding to Alleviate Object Hallucination in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Kim_Fuzzy_Contrastive_Decoding_to_Alleviate_Object_Hallucination_in_Large_Vision-Language_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **Generate, but Verify: Reducing Hallucination in Vision-Language Models with Retrospective Resampling** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5eff08bd064f0cdd92182cdf6fd06b99-Abstract-Conference.html)] | — |
| 2025 | CVPR | **HalLoc: Token-level Localization of Hallucinations for Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Park_HalLoc_Token-level_Localization_of_Hallucinations_for_Vision_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Image Token Matters: Mitigating Hallucination in Discrete Tokenizer-based Large Vision-Language Models via Latent Editing** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a17c939f1bdee90ec74a9c3cb938d8c3-Abstract-Conference.html)] | — |
| 2025 | ICCV | **INTER: Mitigating Hallucination in Large Vision-Language Models by Interaction Guidance Sampling** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Dong_INTER_Mitigating_Hallucination_in_Large_Vision-Language_Models_by_Interaction_Guidance_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Intervening Anchor Token: Decoding Strategy in Alleviating Hallucinations for MLLMs** | [[paper](https://iclr.cc/virtual/2025/poster/27678)] | — |
| 2025 | ICML | **Look Twice Before You Answer: Memory-Space Visual Retracing for Hallucination Mitigation in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/zou25e.html)] | — |
| 2025 | CVPR | **MASH-VLM: Mitigating Action-Scene Hallucination in Video-LLMs through Disentangled Spatial-Temporal Representations** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Bae_MASH-VLM_Mitigating_Action-Scene_Hallucination_in_Video-LLMs_through_Disentangled_Spatial-Temporal_Representations_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **MHALO: Evaluating MLLMs as Fine-grained Hallucination Detectors** | [[paper](https://aclanthology.org/2025.findings-acl.478/)] | — |
| 2025 | NeurIPS | **MIRAGE: Assessing Hallucination in Multimodal Reasoning Chains of MLLM** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b238324b309da12c7446d92c14db9f7e-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Mitigating Hallucination in Large Vision-Language Models through Aligning Attention Distribution to Information Flow** | [[paper](https://aclanthology.org/2025.findings-emnlp.1352/)] | — |
| 2025 | ACL | **Mitigating Hallucination in Multimodal Large Language Model via Hallucination-targeted Direct Preference Optimization** | [[paper](https://aclanthology.org/2025.findings-acl.850/)] | — |
| 2025 | EMNLP | **Mitigating Hallucinations in Large Vision-Language Models by Self-Injecting Hallucinations** | [[paper](https://aclanthology.org/2025.findings-emnlp.746/)] | — |
| 2025 | CVPR | **Mitigating Hallucinations in Large Vision-Language Models via DPO: On-Policy Data Hold the Key** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Mitigating_Hallucinations_in_Large_Vision-Language_Models_via_DPO_On-Policy_Data_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Mitigating Hallucinations in Large Vision-Language Models via Entity-Centric Multimodal Preference Optimization** | [[paper](https://aclanthology.org/2025.emnlp-main.982/)] | — |
| 2025 | EMNLP | **Mitigating Hallucinations in Vision-Language Models through Image-Guided Head Suppression** | [[paper](https://aclanthology.org/2025.emnlp-main.631/)] | — |
| 2025 | ICLR | **Mitigating Modality Prior-Induced Hallucinations in Multimodal Large Language Models via Deciphering Attention Causality** | [[paper](https://iclr.cc/virtual/2025/poster/30629)] | — |
| 2025 | ICML | **Mitigating Object Hallucination in Large Vision-Language Models via Image-Grounded Guidance** | [[paper](https://proceedings.mlr.press/v267/zhao25j.html)] | — |
| 2025 | ICLR | **Mitigating Object Hallucination in MLLMs via Data-augmented Phrase-level Alignment** | [[paper](https://iclr.cc/virtual/2025/poster/27739)] | — |
| 2025 | CVPR | **Mitigating Object Hallucinations in Large Vision-Language Models with Assembly of Global and Local Attention** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/An_Mitigating_Object_Hallucinations_in_Large_Vision-Language_Models_with_Assembly_of_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Mitigating Object Hallucinations in MLLMs via Multi-Frequency Perturbations** | [[paper](https://aclanthology.org/2025.findings-emnlp.64/)] | — |
| 2025 | ACL | **Mixture of Decoding: An Attention-Inspired Adaptive Decoding Strategy to Mitigate Hallucinations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.448/)] | — |
| 2025 | ICLR | **MLLM can see? Dynamic Correction Decoding for Hallucination Mitigation** | [[paper](https://iclr.cc/virtual/2025/poster/30978)] | — |
| 2025 | EMNLP | **Multi-Frequency Contrastive Decoding: Alleviating Hallucinations for Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1452/)] | — |
| 2025 | CVPR | **Nullu: Mitigating Object Hallucinations in Large Vision-Language Models via HalluSpace Projection** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Nullu_Mitigating_Object_Hallucinations_in_Large_Vision-Language_Models_via_HalluSpace_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **ODE: Open-Set Evaluation of Hallucinations in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tu_ODE_Open-Set_Evaluation_of_Hallucinations_in_Multimodal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **On Epistemic Uncertainty of Visual Tokens for Object Hallucinations in Large Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bd6673d95a2a994a5647dca1df91a000-Abstract-Conference.html)] | — |
| 2025 | ICCV | **ONLY: One-Layer Intervention Sufficiently Mitigates Hallucinations in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wan_ONLY_One-Layer_Intervention_Sufficiently_Mitigates_Hallucinations_in_Large_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Reducing Hallucinations in Large Vision-Language Models via Latent Space Steering** | [[paper](https://iclr.cc/virtual/2025/poster/30013)] | — |
| 2025 | ACL | **Reefknot: A Comprehensive Benchmark for Relation Hallucination Evaluation, Analysis and Mitigation in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.322/)] | — |
| 2025 | ACL | **Retrieval Visual Contrastive Decoding to Mitigate Object Hallucinations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.430/)] | — |
| 2025 | ICML | **SECOND: Mitigating Perceptual Hallucination in Vision-Language Models via Selective and Contrastive Decoding** | [[paper](https://proceedings.mlr.press/v267/park25c.html)] | — |
| 2025 | CVPR | **Seeing Far and Clearly: Mitigating Hallucinations in MLLMs with Attention Causal Decoding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tang_Seeing_Far_and_Clearly_Mitigating_Hallucinations_in_MLLMs_with_Attention_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Seeing is Believing? Mitigating OCR Hallucinations in Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6b628a3d7cb8055eb6fd2dd48c586347-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Self-Correcting Decoding with Generative Feedback for Mitigating Hallucinations in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28052)] | — |
| 2025 | ICLR | **Self-Introspective Decoding: Alleviating Hallucinations for Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28166)] | — |
| 2025 | NeurIPS | **Systematic Reward Gap Optimization for Mitigating VLM Hallucinations** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a63ce8e6867a1bf4b4ca62e5077814d9-Abstract-Conference.html)] | — |
| 2025 | ICML | **The Hidden Life of Tokens: Reducing Hallucination of Large Vision-Language Models Via Visual Information Steering** | [[paper](https://proceedings.mlr.press/v267/li25ca.html)] | — |
| 2025 | NeurIPS | **The Mirage of Performance Gains: Why Contrastive Decoding Fails to Mitigate Object Hallucinations in MLLMs?** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2f89a23a19d1617e7fb16d4f7a049ce2-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Treble Counterfactual VLMs: A Causal Approach to Hallucination** | [[paper](https://aclanthology.org/2025.findings-emnlp.1000/)] | — |
| 2025 | ICCV | **TruthPrInt: Mitigating Large Vision-Language Models Object Hallucination Via Latent Truthful-Guided Pre-Intervention** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Duan_TruthPrInt_Mitigating_Large_Vision-Language_Models_Object_Hallucination_Via_Latent_Truthful-Guided_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Understanding and Mitigating Hallucination in Large Vision-Language Models via Modular Attribution and Intervention** | [[paper](https://iclr.cc/virtual/2025/poster/30556)] | — |
| 2025 | CVPR | **VidHalluc: Evaluating Temporal Hallucinations in Multimodal Large Language Models for Video Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_VidHalluc_Evaluating_Temporal_Hallucinations_in_Multimodal_Large_Language_Models_for_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Visual Evidence Prompting Mitigates Hallucinations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.acl-long.205/)] | — |
| 2024 | EMNLP | **AutoHallusion: Automatic Generation of Hallucination Benchmarks for Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.493/)] | — |
| 2024 | ECCV | **BEAF: Observing BEfore-AFter Changes to Evaluate Hallucination in Vision-language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2598)] | — |
| 2024 | ECCV | **CLIP-DPO: Vision-Language Models as a Source of Preference for Fixing Hallucinations in LVLMs** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2238)] | — |
| 2024 | EMNLP | **Does Object Grounding Really Reduce Hallucination of Large Vision-Language Models?** | [[paper](https://aclanthology.org/2024.emnlp-main.159/)] | — |
| 2024 | EMNLP | **EFUF: Efficient Fine-Grained Unlearning Framework for Mitigating Hallucinations in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.67/)] | — |
| 2024 | ICLR | **Evaluating Object Hallucination in Large Vision-Language Models** | [[paper](https://arxiv.org/abs/2305.10355)] [[code](https://github.com/AoiDragon/POPE)] | Shanghai AI Laboratory |
| 2024 | ECCV | **Exploiting Semantic Reconstruction to Mitigate Hallucinations in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1860)] | — |
| 2024 | EMNLP | **FaithScore: Fine-grained Evaluations of Hallucinations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.290/)] | — |
| 2024 | CVPR | **HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models** | [[paper](https://arxiv.org/abs/2310.14566)] [[code](https://github.com/tianyi-lab/HallusionBench)] | Tianjin University |
| 2024 | EMNLP | **Reference-free Hallucination Detection for Large Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.262/)] | — |
| 2024 | ECCV | **Reflective Instruction Tuning: Mitigating Hallucinations in Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2231)] | — |
| 2024 | EMNLP | **V-DPO: Mitigating Hallucination in Large Vision Language Models via Vision-Guided Direct Preference Optimization** | [[paper](https://aclanthology.org/2024.findings-emnlp.775/)] | — |

### Safety, Security, Privacy, and Robustness
_(304 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | CVPR | **A Closed-Form Solution for Debiasing Vision-Language Models with Utility Guarantees Across Modalities and Tasks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lian_A_Closed-Form_Solution_for_Debiasing_Vision-Language_Models_with_Utility_Guarantees_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **A-TPT: Angular Diversity Calibration Properties for Test-Time Prompt Tuning of Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009112)] | — |
| 2026 | ICLR | **AdPO: Enhancing the Adversarial Robustness of Large Vision-Language Models with Preference Optimization** | [[paper](https://iclr.cc/virtual/2026/poster/10010620)] | — |
| 2026 | ICLR | **Adversarial Attacks Already Tell the Answer: Directional Bias-Guided Test-time Defense for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009194)] | — |
| 2026 | CVPR | **Adversarial Style Optimization: Enhancing VLM Jailbreaks by GRPO-based Stylistic Triggers Optimization** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Luo_Adversarial_Style_Optimization_Enhancing_VLM_Jailbreaks_by_GRPO-based_Stylistic_Triggers_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **AGFT: Alignment-Guided Fine-Tuning for Zero-Shot Adversarial Robustness of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cui_AGFT_Alignment-Guided_Fine-Tuning_for_Zero-Shot_Adversarial_Robustness_of_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **An Inverse-Adversarial and Difficulty-Adaptive Robust Vision-Language Model** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3380)] | — |
| 2026 | ICML | **ASRU: Activation Steering Meets Reinforcement Unlearning for Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/guang26a.html)] | — |
| 2026 | ACL | **Asymmetric Relational-Geometry Driven Universal Adversarial Perturbations for Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.393/)] | — |
| 2026 | ICML | **Attacking Gray-Box Large Vision-Language Models with Adaptive SVD-Structured Adversarial Alignment** | [[paper](https://proceedings.mlr.press/v306/liu26c.html)] | — |
| 2026 | ACL | **B-APO: Bias-Targeted Adversarial Preference Optimization for Debiasing Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1843/)] | — |
| 2026 | ICLR | **BEAT: Visual Backdoor Attacks on VLM-based Embodied Agents via Contrastive Trigger Learning** | [[paper](https://iclr.cc/virtual/2026/poster/10009735)] | — |
| 2026 | ICML | **Beyond Fixed Biases: Decoding the Role of Reasoning Uncertainty in MLLM Modality Conflicts** | [[paper](https://proceedings.mlr.press/v306/zhang26fw.html)] | — |
| 2026 | CVPR | **Breaking Multimodal LLM Safety via Video-Driven Prompting** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Breaking_Multimodal_LLM_Safety_via_Video-Driven_Prompting_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **BYORn: Bootstrap Your Own Responses to Defend Large Vision-Language Models Against Backdoor Attacks** | [[paper](https://proceedings.mlr.press/v306/sabolic26a.html)] | — |
| 2026 | NeurIPS | **Can VLMs Reason When to Stop for Human Safety?** | [[paper](https://neurips.cc/virtual/2026/poster/139187)] | — |
| 2026 | ICML | **CBV: Clean-label Backdoor Attacks on Vision Language Models via Diffusion Models** | [[paper](https://proceedings.mlr.press/v306/guo26q.html)] | — |
| 2026 | EMNLP | **CMIE: Cross-Modal Interaction Erasure for MLLM Safety Unlearning via Counterfactual Localization and Subspace Nullification** | [[paper](https://aclanthology.org/2026.emnlp-main.2220/)] | — |
| 2026 | ECCV | **Co-Steer: Cross-Modal Collaborative Steering for Jailbreaking MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4111)] | — |
| 2026 | NeurIPS | **Conceal, Reconstruct, Jailbreak: Exploiting the Reconstruction--Concealment Tradeoff in MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/150908)] | — |
| 2026 | ICML | **DART: Distribution-Aware Adaptive Relational Transfer for Adversarial Attacks against Closed-Source MLLMs** | [[paper](https://proceedings.mlr.press/v306/hu26aw.html)] | — |
| 2026 | EMNLP | **DECENT: Distribution-aware Prototypical Calibration with Fine-grained Voting for VLM Misclassification Detection** | [[paper](https://aclanthology.org/2026.emnlp-main.1665/)] | — |
| 2026 | EMNLP | **Deconstructing Memorization and Generalization: Dual-Level Calibration of Membership Inference Attacks for Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2680/)] | — |
| 2026 | NeurIPS | **Diagnosing and Correcting Bias in MLLM for Long Video Understanding** | [[paper](https://neurips.cc/virtual/2026/poster/154288)] | — |
| 2026 | CVPR | **Diagnosing and Repairing Unsafe Channels in Vision-Language Models via Causal Discovery and Dual-Modal Safety Subspace Projection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fu_Diagnosing_and_Repairing_Unsafe_Channels_in_Vision-Language_Models_via_Causal_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **DiscoVL: Unveiling Disentangled Cross-Modal Representation Learning via Orthogonal Adversarial Regularization for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5039)] | — |
| 2026 | ICLR | **Discrete Latent Features Ablate Adversarial Attack: A Robust Prompt Tuning Framework for VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10007668)] | — |
| 2026 | ECCV | **Disentangling Pictorial Cue Understanding from Language Bias in VLMs via Depth Ordering Task** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3295)] | — |
| 2026 | ICML | **Dissecting the Safety Circuit: Neuronal Intervention for Transferable Adversarial Attacks on VLMs** | [[paper](https://proceedings.mlr.press/v306/xie26f.html)] | — |
| 2026 | EMNLP | **DIVA: Exploiting Cross-Step Conditional Propagation for Visual Jailbreaks in Discrete Diffusion Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2295/)] | — |
| 2026 | ACL | **DMN: A Compositional Framework for Jailbreaking Multimodal LLMs with Multi-Image Inputs** | [[paper](https://aclanthology.org/2026.acl-long.514/)] | — |
| 2026 | EMNLP | **Do VLMs Share Safety Neurons Across Modalities?** | [[paper](https://aclanthology.org/2026.emnlp-main.471/)] | — |
| 2026 | CVPR | **DualMirage: Hunting Stealthy Multimodal LLM Agents via CAPTCHAs with Contour and Adversarial Illusions** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_DualMirage_Hunting_Stealthy_Multimodal_LLM_Agents_via_CAPTCHAs_with_Contour_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **DualSteer: Dual-Space Steering for Robust Jailbreak Mitigation of Large Vision Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153216)] | — |
| 2026 | ECCV | **DualTAP: A Dual-Task Adversarial Protector for Mobile MLLM Agents** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4393)] | — |
| 2026 | CVPR | **Dynamic Token Reweighting for Robust Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_Dynamic_Token_Reweighting_for_Robust_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Even Sailors Need Calm Seas: Taming the Geometry of VLMs for Fast Adversarial Fine-Tuning** | [[paper](https://neurips.cc/virtual/2026/poster/150866)] | — |
| 2026 | CVPR | **Evolving Contextual Safety in Multi-Modal Large Language Models via Inference-Time Self-Reflective Memory** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Evolving_Contextual_Safety_in_Multi-Modal_Large_Language_Models_via_Inference-Time_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Forgetting Across Modalities: Unlearning in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1327/)] | — |
| 2026 | ICLR | **From ``Sure" to ``Sorry": Detecting Jailbreak in Large Vision Language Model via JailNeurons** | [[paper](https://iclr.cc/virtual/2026/poster/10007389)] | — |
| 2026 | ICLR | **From Evaluation to Defense: Advancing Safety in Video Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009546)] | — |
| 2026 | ICML | **From Internal Diagnosis to External Auditing: A VLM-Driven Paradigm for Data-Free Online Backdoor Defense** | [[paper](https://proceedings.mlr.press/v306/xu26bv.html)] | — |
| 2026 | EMNLP | **Fully Unleashing the Multimodal Attacker: Meta-Adaptive Jailbreaking of Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.258/)] | — |
| 2026 | ACL | **GAMBIT: A Gamified Jailbreak Framework for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.367/)] | — |
| 2026 | ECCV | **GenRecal: Generation after Recalibration from Large to Small Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4989)] | — |
| 2026 | EMNLP | **GGSS: Geodesic-Gated Spherical Steering for Inference-Time Debiasing of Generative Vision-Language Models** | [[paper](https://arxiv.org/abs/2608.25375)] [[code](https://github.com/dukesun99/GGSS)] | Magellan Technology Research Institute |
| 2026 | ACL | **Ghost in the Shell: Synonym-Aware Logit Shaping Fingerprint for Copyright Protection of Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.273/)] | — |
| 2026 | ICLR | **GuardAlign: Test-time Safety Alignment in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008879)] | — |
| 2026 | ECCV | **Guardrail-Agnostic Societal Bias Evaluation in Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3628)] | — |
| 2026 | ACL | **Hard to Read, Easy to Jailbreak: How Visual Degradation Bypasses MLLM Safety Alignment** | [[paper](https://aclanthology.org/2026.findings-acl.983/)] | — |
| 2026 | CVPR | **Hierarchically Robust Zero-shot Vision-language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Dong_Hierarchically_Robust_Zero-shot_Vision-language_Models_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **How Far Are VLMs from Privacy Awareness in the Physical World? An Empirical Study** | [[paper](https://neurips.cc/virtual/2026/poster/151382)] | — |
| 2026 | EMNLP | **How Robust is OCR-Reasoning? Evaluating OCR-Reasoning Robustness of Vision-Language Models under Visual Perturbations** | [[paper](https://aclanthology.org/2026.emnlp-main.226/)] | — |
| 2026 | CVPR | **IAG: Input-aware Backdoor Attack on VLM-based Visual Grounding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_IAG_Input-aware_Backdoor_Attack_on_VLM-based_Visual_Grounding_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Identifying Robust Neural Pathways: Few-Shot Adversarial Mask Tuning for Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007728)] | — |
| 2026 | CVPR | **Improving Calibration in Test-Time Prompt Tuning for Vision-Language Models via Data-Free Flatness-Aware Prompt Pretraining** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jang_Improving_Calibration_in_Test-Time_Prompt_Tuning_for_Vision-Language_Models_via_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Infinite Babble: Inflating 3D Vision-Language Model Inference Overhead via Adversarial Geometric Perturbation** | [[paper](https://aclanthology.org/2026.findings-acl.259/)] | — |
| 2026 | CVPR | **Interpretable Debiasing of Vision-Language Models for Social Fairness** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/An_Interpretable_Debiasing_of_Vision-Language_Models_for_Social_Fairness_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Jailbreaking Multimodal Large Language Models using Multi-Clip Video** | [[paper](https://aclanthology.org/2026.acl-long.1186/)] | — |
| 2026 | ICML | **Jailbreaking Vision-Language Models Through the Visual Modality** | [[paper](https://proceedings.mlr.press/v306/azulay26a.html)] | — |
| 2026 | CVPR | **Jailbreaking Vision-Language Models via Dissonance-Guided Suffix Optimization and Image-Phrase Injection** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Pi_Jailbreaking_Vision-Language_Models_via_Dissonance-Guided_Suffix_Optimization_and_Image-Phrase_Injection_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Jury Duty: Calibration and Orientation Failures in MLLM-as-a-Judge Under Cultural Ambiguity** | [[paper](https://aclanthology.org/2026.emnlp-main.2467/)] | — |
| 2026 | ICLR | **Knowledge Externalization: Reversible Unlearning and Modular Retrieval in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008823)] | — |
| 2026 | EMNLP | **Learning to Detect Unseen Jailbreak Attacks in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.94/)] | — |
| 2026 | ICLR | **Let's Think in Two Steps: Mitigating Agreement Bias in MLLMs with Self-Grounded Verification** | [[paper](https://iclr.cc/virtual/2026/poster/10007102)] | — |
| 2026 | ICML | **Leveraging Evidence Priors for Robust Prompt Learning under Noisy Supervision in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zou26m.html)] | — |
| 2026 | NeurIPS | **Lie Routing Vision Language Models for View-Robust 3D Understanding** | [[paper](https://neurips.cc/virtual/2026/poster/149198)] | — |
| 2026 | ICML | **MADA-Attack: Transferable Multi-modal Attention Distraction Adversarial Attack against Vision Language Models** | [[paper](https://proceedings.mlr.press/v306/qin26a.html)] | — |
| 2026 | ACL | **Making MLLMs Blind: Adversarial Smuggling Attacks in MLLM Content Moderation** | [[paper](https://aclanthology.org/2026.findings-acl.1006/)] | — |
| 2026 | EMNLP | **MAViQ: Memory-Augmented Visual Querying for Multi-Turn MLLM Jailbreaks** | [[paper](https://aclanthology.org/2026.emnlp-main.1097/)] | — |
| 2026 | ACL | **Measuring Social Bias in Vision-Language Models with Face-Only Counterfactuals from Real Photos** | [[paper](https://aclanthology.org/2026.acl-long.1857/)] | — |
| 2026 | EMNLP | **Mechanistic Diagnostics of Spatial Lexical Bias in Multimodal Large Language Model Spatial Reasoning** | [[paper](https://aclanthology.org/2026.emnlp-main.2575/)] | — |
| 2026 | EMNLP | **Med-R2: An Adversarial Benchmark for Evidence-Grounded Reasoning in Medical VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1480/)] | — |
| 2026 | ICML | **Meerkat-VL: Implicit Risk Safety Alignment in Multimodal LLMs via Perceptual Reasoning and Self-Verification** | [[paper](https://proceedings.mlr.press/v306/zhou26ae.html)] | — |
| 2026 | CVPR | **MERLIN: Building Low-SNR Robust Multimodal LLMs for Electromagnetic Signals** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Shen_MERLIN_Building_Low-SNR_Robust_Multimodal_LLMs_for_Electromagnetic_Signals_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **MIDAS: Multi-Image Dispersion and Semantic Reconstruction for Jailbreaking MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10006971)] | — |
| 2026 | ICML | **Mitigating Perceptual Judgment Bias in Multimodal LLM-as-a-Judge via Perceptual Perturbation and Reward Modeling** | [[paper](https://proceedings.mlr.press/v306/park26c.html)] | — |
| 2026 | EMNLP | **MLLMCLIP: Feature-Level Distillation of MLLM for Robust Vision-Language Representations** | [[paper](https://aclanthology.org/2026.emnlp-main.1187/)] | — |
| 2026 | NeurIPS | **MLLMEraser: Achieving Test-Time Unlearning in Multimodal Large Language Models through Activation Steering** | [[paper](https://neurips.cc/virtual/2026/poster/155572)] | — |
| 2026 | ICML | **MLUBench: A Benchmark for Lifelong Unlearning Evaluation in MLLMs** | [[paper](https://proceedings.mlr.press/v306/li26z.html)] | — |
| 2026 | ACL | **MM-JudgeBias: A Benchmark for Evaluating Compositional Biases in MLLM-as-a-Judge** | [[paper](https://aclanthology.org/2026.acl-long.1162/)] | — |
| 2026 | ACL | **MTMCS-Bench: Evaluating Contextual Safety of Multimodal Large Language Models in Multi-Turn Dialogues** | [[paper](https://aclanthology.org/2026.findings-acl.96/)] | — |
| 2026 | CVPR | **Multi-Paradigm Collaborative Adversarial Attack Against Multi-Modal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Multi-Paradigm_Collaborative_Adversarial_Attack_Against_Multi-Modal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **MultiPriv: Benchmarking Individual-Level Privacy Reasoning in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/sun26t.html)] | — |
| 2026 | ACL | **Nash-Pruned CredMAS: Dynamic Panel Pruning for VLM-MAS using Nash-based Selection and Doubly-Robust Credits** | [[paper](https://aclanthology.org/2026.findings-acl.1975/)] | — |
| 2026 | ACL | **OFFSIDE: Benchmarking Unlearning Misinformation in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.613/)] | — |
| 2026 | CVPR | **Omni-Attack: Adversarial Attacks on Open-Ended VQA in Black-Box Multimodal LLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_Omni-Attack_Adversarial_Attacks_on_Open-Ended_VQA_in_Black-Box_Multimodal_LLMs_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Omni-Embed-Audio: Leveraging Multimodal LLMs for Robust Audio-Text Retrieval** | [[paper](https://aclanthology.org/2026.acl-long.1038/)] | — |
| 2026 | ICML | **On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs** | [[paper](https://proceedings.mlr.press/v306/zhao26am.html)] | — |
| 2026 | ICML | **On the Adversarial Robustness of Large Vision-Language Models under Visual Token Compression** | [[paper](https://proceedings.mlr.press/v306/zhang26dl.html)] | — |
| 2026 | ECCV | **PACO: Stabilizing Vision Embeddings along Local Paths for Robust Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5070)] | — |
| 2026 | NeurIPS | **Partition-Aware Unlearning for Removing Spurious Correlations in Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139381)] | — |
| 2026 | ICLR | **Pay Less Attention to Function Words for Free Robustness of Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011562)] | — |
| 2026 | ACL | **PII-VisBench: Evaluating Personally Identifiable Information Safety in Vision Language Models Along a Continuum of Visibility** | [[paper](https://aclanthology.org/2026.findings-acl.501/)] | — |
| 2026 | ICLR | **Pragma-VL: Towards a Pragmatic Arbitration of Safety and Helpfulness in MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010080)] | — |
| 2026 | ECCV | **Prefill-Time Interventions against Adversarial Attacks on Large Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3805)] | — |
| 2026 | ACL | **Probing Multimodal Large Language Models on Cognitive Biases in Chinese Short-Video Misinformation** | [[paper](https://aclanthology.org/2026.findings-acl.616/)] | — |
| 2026 | ICLR | **Prompt-Robust Vision-Language Models via Meta-Finetuning** | [[paper](https://iclr.cc/virtual/2026/poster/10011594)] | — |
| 2026 | ECCV | **Read or Ignore? A Unified Benchmark for Typographic-Attack Robustness and Text Recognition in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4589)] | — |
| 2026 | CVPR | **ReCALL: Recalibrating Capability Degradation for MLLM-based Composed Image Retrieval** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_ReCALL_Recalibrating_Capability_Degradation_for_MLLM-based_Composed_Image_Retrieval_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **ReCon: Active Defense against Large Vision-Language Model Jailbreaks via Reverse Safety Concept Injection** | [[paper](https://aclanthology.org/2026.findings-acl.1173/)] | — |
| 2026 | ACL | **Reference Attack: A New Cross-Modal Jailbreaking Attack against Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.812/)] | — |
| 2026 | ICLR | **Rethinking Bottlenecks in Safety Fine-Tuning of Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10010374)] | — |
| 2026 | ACL | **Rethinking Jailbreak Detection of Large Vision Language Models with Representational Contrastive Scoring** | [[paper](https://aclanthology.org/2026.acl-long.992/)] | — |
| 2026 | ACL | **Rethinking Post-Unlearning Behavior of Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.854/)] | — |
| 2026 | ECCV | **Rethinking Visual Privacy: A Compositional Privacy Risk Framework for Severity Assessment with VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5562)] | — |
| 2026 | ICLR | **Revisiting Confidence Calibration for Misclassification Detection in VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008435)] | — |
| 2026 | ICML | **Risk Awareness Injection: Calibrating Vision-Language Models for Safety without Compromising Utility** | [[paper](https://proceedings.mlr.press/v306/wang26ac.html)] | — |
| 2026 | ICML | **Robust Vision-Language Models via Manifold-Adversarial Adapters** | [[paper](https://proceedings.mlr.press/v306/li26hs.html)] | — |
| 2026 | ICML | **Robust-U1: Can MLLMs Self-Recover Corrupted Visual Content for Robust Understanding?** | [[paper](https://proceedings.mlr.press/v306/tang26d.html)] | — |
| 2026 | ICML | **Robustifying Vision-Language Models via Test-Time Prompt Adaptation** | [[paper](https://proceedings.mlr.press/v306/zhu26au.html)] | — |
| 2026 | NeurIPS | **RobustPruner: Decoupled Relevance and Uncertainty for Efficient Visual Token Pruning in MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153328)] | — |
| 2026 | ECCV | **Safe Responses Matter: Output-Aware Safety Guardrail Mitigate Over-Refusal in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4143)] | — |
| 2026 | NeurIPS | **Safety Geometry Collapse in Multimodal LLMs and Adaptive Drift Correction** | [[paper](https://neurips.cc/virtual/2026/poster/149571)] | — |
| 2026 | ICLR | **Safety Mirage: How Spurious Correlations Undermine VLM Safety Fine-Tuning and Can Be Mitigated by Machine Unlearning** | [[paper](https://iclr.cc/virtual/2026/poster/10009564)] | — |
| 2026 | EMNLP | **Safety-Aware Contrastive Decoding for Contextual Safety in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.189/)] | — |
| 2026 | ACL | **SafetyALFRED: Evaluating Safety-Conscious Planning of Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1852/)] | — |
| 2026 | CVPR | **Scaling Test-Time Robustness of Vision-Language Models via Self-Critical Inference Framework** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tang_Scaling_Test-Time_Robustness_of_Vision-Language_Models_via_Self-Critical_Inference_Framework_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Seeing No Evil: Blinding Large Vision-Language Models to Safety Instructions via Adversarial Attention Hijacking** | [[paper](https://aclanthology.org/2026.acl-long.833/)] | — |
| 2026 | ICML | **Self-Calibrated Consistency can Fight Back for Adversarial Robustness in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/liu26ac.html)] | — |
| 2026 | ICML | **Self-Captioning Multimodal Interaction Tuning: Amplifying Exploitable Redundancies for Robust Vision Language Models** | [[paper](https://proceedings.mlr.press/v306/ryan26a.html)] | — |
| 2026 | ICML | **Semantic Robustness Certification for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/yang26bd.html)] | — |
| 2026 | ICML | **Semantic Router: On the Feasibility of Hijacking MLLMs via a Single Adversarial Perturbation** | [[paper](https://proceedings.mlr.press/v306/li26co.html)] | — |
| 2026 | EMNLP | **SGM: Safety Glasses for Multimodal Large Language Models via Neuron-Level Detoxification** | [[paper](https://aclanthology.org/2026.emnlp-main.61/)] | — |
| 2026 | ACL | **SGPVT: Self-Generated Proximal Visual Tokens for Mitigating Proximal Collateral Damage in MLLM Unlearning** | [[paper](https://aclanthology.org/2026.acl-long.442/)] | — |
| 2026 | CVPR | **Similarity-as-Evidence: Calibrating Overconfident VLMs for Interpretable and Label-Efficient Medical Active Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_Similarity-as-Evidence_Calibrating_Overconfident_VLMs_for_Interpretable_and_Label-Efficient_Medical_Active_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **SlowBA: An efficiency backdoor attack towards VLM-based GUI agents** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5078)] | — |
| 2026 | NeurIPS | **Spectral Rank Calibration for Continual LoRA Merging in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149873)] | — |
| 2026 | NeurIPS | **SphMind: Towards Robust, Training-Free VLM-based Spatial Reasoning with a 360 Camera** | [[paper](https://neurips.cc/virtual/2026/poster/155138)] | — |
| 2026 | ICML | **SS-TPT: Stability and Suitability-Guided Test-Time Prompt Tuning for Adversarially Robust Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/kim26bt.html)] | — |
| 2026 | NeurIPS | **Stage-wise Attention-Guided Region Sequencing for Adversarial Attacks on Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149114)] | — |
| 2026 | ICML | **Steal the Patch Size: Adversarially Manipulate Vision Language Models** | [[paper](https://proceedings.mlr.press/v306/hu26b.html)] | — |
| 2026 | ACL | **StructBreak: Structural Cognitive Overload-Induced Safety Failures in MLLMs** | [[paper](https://aclanthology.org/2026.findings-acl.293/)] | — |
| 2026 | NeurIPS | **Surrogate Calibration for Transferable Adversarial Attacks against Black-Box MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153121)] | — |
| 2026 | CVPR | **TANGO: Text-Anchored Guided Optimization for Robust Fine-tuning Vision-Language Models under Label Noise** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Ma_TANGO_Text-Anchored_Guided_Optimization_for_Robust_Fine-tuning_Vision-Language_Models_under_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **TCAP: Tri-Component Attention Profiling for Unsupervised Backdoor Detection in MLLM Fine-Tuning** | [[paper](https://proceedings.mlr.press/v306/liu26ag.html)] | — |
| 2026 | CVPR | **Test-Time Attention Purification for Backdoored Large Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Test-Time_Attention_Purification_for_Backdoored_Large_Vision_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Test-Time Debiasing with Probabilistic Prompts via Wasserstein Distance in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/wang26di.html)] | — |
| 2026 | NeurIPS | **The Adversarial Gait: Detecting Visual Adversarial Attacks against Vision-Language Models via Self-Targeted Gradient Characterization** | [[paper](https://neurips.cc/virtual/2026/poster/149384)] [[code](https://github.com/gerkbyrd/AdverStep/tree/main)] | — |
| 2026 | EMNLP | **The Mirage of Calibrated Confidence: Trajectory-Independence of Verbalized Confidence in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1506/)] | — |
| 2026 | ACL | **The Side Effects of Being Smart: Safety Risks in MLLMs’ Multi-Image Reasoning** | [[paper](https://aclanthology.org/2026.acl-long.1710/)] | — |
| 2026 | ICLR | **The Unseen Bias: How Norm Discrepancy in Pre-Norm MLLMs Leads to Visual Information Loss** | [[paper](https://iclr.cc/virtual/2026/poster/10010482)] | — |
| 2026 | ICML | **TokenSwap: Backdoor Attack on the Compositional Understanding of Large Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/zhang26fr.html)] | — |
| 2026 | ICLR | **Toward Universal and Transferable Jailbreak Attacks on Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009353)] | — |
| 2026 | ECCV | **Towards Benign Memory Forgetting for Selective Multimodal Large Language Model Unlearning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4358)] | — |
| 2026 | ICML | **Towards Fine-Grained Robustness: Attention-Guided Test-Time Prompt Tuning for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/hai26a.html)] | — |
| 2026 | ACL | **Towards Mitigating Modality Bias in Vision-Language Models for Temporal Action Localization** | [[paper](https://aclanthology.org/2026.acl-long.508/)] | — |
| 2026 | CVPR | **Towards Reasoning-Preserving Unlearning in Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Towards_Reasoning-Preserving_Unlearning_in_Multimodal_Large_Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Towards Robust Multimodal Large Language Models Against Jailbreak Attacks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yin_Towards_Robust_Multimodal_Large_Language_Models_Against_Jailbreak_Attacks_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **Transferable and Stealthy Adversarial Attacks on Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007653)] | — |
| 2026 | ICML | **TranX-Adapter: Bridging Artifacts and Semantics within MLLMs for Robust AI-generated Image Detection** | [[paper](https://proceedings.mlr.press/v306/wang26cj.html)] | — |
| 2026 | ICLR | **Tug-of-War No More: Harmonizing Accuracy and Robustness in Vision-Language Models via Stability-Aware Task Vector Merging** | [[paper](https://iclr.cc/virtual/2026/poster/10010136)] | — |
| 2026 | ACL | **UMMF: Protecting Copyright of Large Vision-Language Models through Unlearning-based Multimodal Memorization Fingerprint** | [[paper](https://aclanthology.org/2026.acl-long.429/)] | — |
| 2026 | NeurIPS | **Understanding and Defending VLM Jailbreaks via Jailbreak-Related Representation Shift** | [[paper](https://neurips.cc/virtual/2026/poster/149596)] [[code](https://github.com/LeeQueue513/JRS-Rem)] | — |
| 2026 | ICML | **Uni-DocRobust: Universal Plug-and-Play Robustness Enhancement for Multi-modal LLMs via Feature Restoration** | [[paper](https://proceedings.mlr.press/v306/zhou26aw.html)] | — |
| 2026 | ECCV | **UrbanAlign: Post-hoc Semantic Calibration for VLM-Human Preference Alignment** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4316)] | — |
| 2026 | ACL | **USB: A COMPREHENSIVE AND UNIFIED SAFETY EVALUATION BENCHMARK FOR MULTIMODAL LARGE LANGUAGE MODELS** | [[paper](https://aclanthology.org/2026.acl-long.970/)] | — |
| 2026 | ICML | **VERA-V: Variational Inference Framework for Jailbreaking Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/liao26d.html)] | — |
| 2026 | EMNLP | **ViD: Vision-Dominant Gender Bias Mitigation for Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.93/)] | — |
| 2026 | ACL | **VIGNETTE: Socially Grounded Bias Evaluation for Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.712/)] | — |
| 2026 | ICLR | **Vision Language Models are Biased** | [[paper](https://iclr.cc/virtual/2026/poster/10010794)] | — |
| 2026 | ACL | **Visual Interference in Speech Evaluation: Cultural Asymmetry and Cross-Modal Bias in MLLMs** | [[paper](https://aclanthology.org/2026.findings-acl.1362/)] | — |
| 2026 | ACL | **VL-Calibration: Decoupled Confidence Calibration for Large Vision-Language Models Reasoning** | [[paper](https://aclanthology.org/2026.acl-long.2074/)] | — |
| 2026 | CVPR | **VL-Eraser: Vacuum Distillation for Machine Unlearning in Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VL-Eraser_Vacuum_Distillation_for_Machine_Unlearning_in_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **VLM-RobustBench: A Comprehensive Benchmark for Robustness of Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/saxena26b.html)] | — |
| 2026 | ACL | **VLMGuard-R1: Proactive Safety Alignment for VLMs via Reasoning-Driven Prompt Optimization** | [[paper](https://aclanthology.org/2026.findings-acl.1986/)] | — |
| 2026 | ECCV | **VLMSysTrojan: Stealthy System-Aware Backdoor Attacks Against Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3928)] | — |
| 2026 | ACL | **VLURes: Benchmarking Long-Text Grounding and Cross-Lingual Robustness in Vision Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1367/)] | — |
| 2026 | ACL | **When Helpers Become Hazards: A Benchmark for Analyzing Multimodal LLM-Powered Safety in Daily Life** | [[paper](https://aclanthology.org/2026.findings-acl.1446/)] | — |
| 2026 | NeurIPS | **When Trackers Fail: VLM-Guided Verification and Recovery for Robust Video Object Segmentation** | [[paper](https://neurips.cc/virtual/2026/poster/155733)] | — |
| 2026 | ACL | **When Vision-Language Models Judge Without Seeing: Exposing Informativeness Bias** | [[paper](https://aclanthology.org/2026.acl-long.703/)] | — |
| 2026 | EMNLP | **Why does Weak-OOD Help? A Further Step Towards Understanding Jailbreaking VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1980/)] | — |
| 2026 | ICML | **WMVLM: Evaluating Diffusion Model Image Watermarking via Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/yang26bs.html)] | — |
| 2026 | NeurIPS | **Words Before Pixels: Selective Modality Routing for Vision-Language Model Unlearning** | [[paper](https://neurips.cc/virtual/2026/poster/152527)] | — |
| 2025 | ACL | **3DM: Distill, Dynamic Drop, and Merge for Debiasing Multi-modal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.722/)] | — |
| 2025 | EMNLP | **AdaTP: Attention-Debiased Token Pruning for Video Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.174/)] | — |
| 2025 | NeurIPS | **AdvEDM: Fine-grained Adversarial Attack against VLM-based Embodied Agents** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c7722541ce9a91b9db1672ed8e4f5025-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Adversarial Attacks against Closed-Source MLLMs via Feature Optimal Alignment** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/540a3bf4863672cdaebfed69fa2ce335-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Adversary-Aware DPO: Enhancing Safety Alignment in Vision Language Models via Adversarial Training** | [[paper](https://aclanthology.org/2025.findings-emnlp.735/)] | — |
| 2025 | CVPR | **Anyattack: Towards Large-scale Self-supervised Adversarial Attacks on Vision-language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Anyattack_Towards_Large-scale_Self-supervised_Adversarial_Attacks_on_Vision-language_Models_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **Approximate Domain Unlearning for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1f6af963e891e7efa229c24a1607fa7f-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Attack as Defense: Safeguarding Large Vision-Language Models from Jailbreaking by Adversarial Attacks** | [[paper](https://aclanthology.org/2025.findings-emnlp.1095/)] | — |
| 2025 | NeurIPS | **Backdoor Cleaning without External Guidance in MLLM Fine-tuning** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/23e6f78bdec844a9f7b6c957de2aae91-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Backdooring Vision-Language Models with Out-Of-Distribution Data** | [[paper](https://iclr.cc/virtual/2025/poster/28044)] | — |
| 2025 | CVPR | **BadToken: Token-level Backdoor Attacks to Multi-modal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yuan_BadToken_Token-level_Backdoor_Attacks_to_Multi-modal_Large_Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **Benchmarking and Mitigating MCQA Selection Bias of Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1703/)] | — |
| 2025 | ICLR | **Benchmarking Vision Language Model Unlearning via Fictitious Facial Identity Dataset** | [[paper](https://iclr.cc/virtual/2025/poster/31229)] | — |
| 2025 | EMNLP | **Beyond Spurious Signals: Debiasing Multimodal Large Language Models via Counterfactual Inference and Adaptive Expert Routing** | [[paper](https://aclanthology.org/2025.findings-emnlp.205/)] | — |
| 2025 | ACL | **Biases Propagate in Encoder-based Vision-Language Models: A Systematic Analysis From Intrinsic Measures to Zero-shot Retrieval Outcomes** | [[paper](https://aclanthology.org/2025.findings-acl.955/)] | — |
| 2025 | ICLR | **BlueSuffix: Reinforced Blue Teaming for Vision-Language Models Against Jailbreak Attacks** | [[paper](https://iclr.cc/virtual/2025/poster/27811)] | — |
| 2025 | ICCV | **Boosting MLLM Reasoning with Text-Debiased Hint-GRPO** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Huang_Boosting_MLLM_Reasoning_with_Text-Debiased_Hint-GRPO_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Calibrating MLLM-as-a-judge via Multimodal Bayesian Prompt Ensembles** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Slyman_Calibrating_MLLM-as-a-judge_via_Multimodal_Bayesian_Prompt_Ensembles_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Can’t See the Forest for the Trees: Benchmarking Multimodal Safety Awareness for Multimodal LLMs** | [[paper](https://aclanthology.org/2025.acl-long.832/)] | — |
| 2025 | CVPR | **Chain of Attack: On the Robustness of Vision-Language Models Against Transfer-Based Adversarial Attacks** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xie_Chain_of_Attack_On_the_Robustness_of_Vision-Language_Models_Against_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Con Instruction: Universal Jailbreaking of Multimodal Large Language Models via Non-Textual Modalities** | [[paper](https://aclanthology.org/2025.acl-long.146/)] | — |
| 2025 | ICLR | **Cross-Modal Safety Mechanism Transfer in Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/31036)] | — |
| 2025 | CVPR | **Debiasing Multimodal Large Language Models via Noise-Aware Preference Optimization** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Debiasing_Multimodal_Large_Language_Models_via_Noise-Aware_Preference_Optimization_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **DIS-CO: Discovering Copyrighted Content in VLMs Training Data** | [[paper](https://proceedings.mlr.press/v267/duarte25a.html)] | — |
| 2025 | CVPR | **Distraction is All You Need for Multimodal Large Language Model Jailbreaking** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Distraction_is_All_You_Need_for_Multimodal_Large_Language_Model_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Don’t Miss the Forest for the Trees: Attentional Vision Calibration for Large Vision Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.99/)] | — |
| 2025 | ICLR | **DynaMath: A Dynamic Visual Benchmark for Evaluating Mathematical Reasoning Robustness of Vision Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/29415)] | — |
| 2025 | ICML | **ERICT: Enhancing Robustness by Identifying Concept Tokens in Zero-Shot Vision Language Models** | [[paper](https://proceedings.mlr.press/v267/dong25o.html)] | — |
| 2025 | ICLR | **ETA: Evaluating Then Aligning Safety of Vision Language Models at Inference Time** | [[paper](https://iclr.cc/virtual/2025/poster/29674)] | — |
| 2025 | ICLR | **Failures to Find Transferable Image Jailbreaks Between Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27813)] | — |
| 2025 | EMNLP | **FC-Attack: Jailbreaking Multimodal Large Language Models via Auto-Generated Flowcharts** | [[paper](https://aclanthology.org/2025.findings-emnlp.494/)] | — |
| 2025 | NeurIPS | **Fit the Distribution: Cross-Image/Prompt Adversarial Attacks on Multimodal Large Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6cd3ac24cdb789beeaa9f7145670fcae-Abstract-Conference.html)] | — |
| 2025 | ICML | **FOCoOp: Enhancing Out-of-Distribution Robustness in Federated Prompt Learning for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/liao25e.html)] | — |
| 2025 | ACL | **FREE: Fast and Robust Vision Language Models with Early Exits** | [[paper](https://aclanthology.org/2025.findings-acl.1209/)] | — |
| 2025 | CVPR | **From Head to Tail: Towards Balanced Representation in Large Vision-Language Models through Adaptive Data Calibration** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Song_From_Head_to_Tail_Towards_Balanced_Representation_in_LargeVision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **GS-Bias: Global-Spatial Bias Learner for Single-Image Test-Time Adaptation of Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/huang25aw.html)] | — |
| 2025 | ICML | **Handling Imbalanced Pseudolabels for Vision-Language Models with Concept Alignment and Confusion-Aware Calibrated Margin** | [[paper](https://proceedings.mlr.press/v267/wang25f.html)] | — |
| 2025 | ICCV | **Heuristic-Induced Multimodal Risk Distribution Jailbreak Attack for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ma_Heuristic-Induced_Multimodal_Risk_Distribution_Jailbreak_Attack_for_Multimodal_Large_Language_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Hidden Ghost Hand: Unveiling Backdoor Vulnerabilities in MLLM-Powered Mobile GUI Agents** | [[paper](https://aclanthology.org/2025.findings-emnlp.411/)] | — |
| 2025 | ACL | **HiddenDetect: Detecting Jailbreak Attacks against Multimodal Large Language Models via Monitoring Hidden States** | [[paper](https://aclanthology.org/2025.acl-long.724/)] | — |
| 2025 | ACL | **Hierarchical Safety Realignment: Lightweight Restoration of Safety in Pruned Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.394/)] | — |
| 2025 | ICLR | **How Does Vision-Language Adaptation Impact the Safety of Vision Language Models?** | [[paper](https://iclr.cc/virtual/2025/poster/28921)] | — |
| 2025 | CVPR | **Hyperbolic Safety-Aware Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Poppi_Hyperbolic_Safety-Aware_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **IDEATOR: Jailbreaking and Benchmarking Large Vision-Language Models Using Themselves** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_IDEATOR_Jailbreaking_and_Benchmarking_Large_Vision-Language_Models_Using_Themselves_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **Identifying and Mitigating Position Bias of Multi-image Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tian_Identifying_and_Mitigating_Position_Bias_of_Multi-image_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Immune: Improving Safety Against Jailbreaks in Multi-modal LLMs via Inference-Time Alignment** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Ghosal_Immune_Improving_Safety_Against_Jailbreaks_in_Multi-modal_LLMs_via_Inference-Time_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **Improving Zero-Shot Adversarial Robustness in Vision-Language Models by Closed-form Alignment of Adversarial Path Simplices** | [[paper](https://proceedings.mlr.press/v267/dong25f.html)] | — |
| 2025 | NeurIPS | **JailBound: Jailbreaking Internal Safety Boundaries of Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/251dfbb30842419cf942cd57849f09e8-Abstract-Conference.html)] | — |
| 2025 | ACL | **Jailbreak Large Vision-Language Models Through Multi-Modal Linkage** | [[paper](https://aclanthology.org/2025.acl-long.74/)] | — |
| 2025 | ICCV | **Jailbreaking Multimodal Large Language Models via Shuffle Inconsistency** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhao_Jailbreaking_Multimodal_Large_Language_Models_via_Shuffle_Inconsistency_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Layer-wise Alignment: Examining Safety Alignment Across Image Encoder Layers in Vision Language Models** | [[paper](https://proceedings.mlr.press/v267/bachu25a.html)] | — |
| 2025 | NeurIPS | **Learning Robust Vision-Language Models from Natural Latent Spaces** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e75c198ec770e78fd3851845e85c65d9-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Looking Beyond Text: Reducing Language Bias in Large Vision-Language Models via Multimodal Dual-Attention and Soft-Image Guidance** | [[paper](https://aclanthology.org/2025.emnlp-main.995/)] | — |
| 2025 | EMNLP | **Making Every Step Effective: Jailbreaking Large Vision-Language Models Through Hierarchical KV Equalization** | [[paper](https://aclanthology.org/2025.findings-emnlp.618/)] | — |
| 2025 | EMNLP | **MemeArena: Automating Context-Aware Unbiased Evaluation of Harmfulness Understanding for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.890/)] | — |
| 2025 | EMNLP | **Mixed Signals: Decoding VLMs’ Reasoning and Underlying Bias in Vision-Language Conflict** | [[paper](https://aclanthology.org/2025.findings-emnlp.1351/)] | — |
| 2025 | CVPR | **MLLM-as-a-Judge for Image Safety without Human Labeling** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_MLLM-as-a-Judge_for_Image_Safety_without_Human_Labeling_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **MMBoundary: Advancing MLLM Knowledge Boundary Awareness through Reasoning Step Confidence Calibration** | [[paper](https://aclanthology.org/2025.acl-long.802/)] | — |
| 2025 | ACL | **MMRefine: Unveiling the Obstacles to Robust Refinement in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.1378/)] | — |
| 2025 | ACL | **MMUnlearner: Reformulating Multimodal Machine Unlearning in the Era of Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.375/)] | — |
| 2025 | ACL | **Modality-Aware Neuron Pruning for Unlearning in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.acl-long.295/)] | — |
| 2025 | EMNLP | **Multifaceted Evaluation of Audio-Visual Capability for MLLMs: Effectiveness, Efficiency, Generalizability and Robustness** | [[paper](https://aclanthology.org/2025.findings-emnlp.54/)] | — |
| 2025 | ACL | **MVTamperBench: Evaluating Robustness of Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.963/)] | — |
| 2025 | CVPR | **On the Zero-shot Adversarial Robustness of Vision-Language Models: A Truly Zero-shot and Training-free Approach** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Tong_On_the_Zero-shot_Adversarial_Robustness_of_Vision-Language_Models_A_Truly_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Overcoming Shortcut Problem in VLM for Robust Out-of-Distribution Detection** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Xu_Overcoming_Shortcut_Problem_in_VLM_for_Robust_Out-of-Distribution_Detection_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Playing the Fool: Jailbreaking LLMs and Multimodal LLMs with Out-of-Distribution Strategy** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Jeong_Playing_the_Fool_Jailbreaking_LLMs_and_Multimodal_LLMs_with_Out-of-Distribution_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **PRISM: Reducing Spurious Implicit Biases in Vision-Language Models with LLM-Guided Embedding Projection** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Molahasani_PRISM_Reducing_Spurious_Implicit_Biases_in_Vision-Language_Models_with_LLM-Guided_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Privacy-Preserving Personalized Federated Prompt Learning for Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30385)] | — |
| 2025 | ICCV | **Probabilistic Prototype Calibration of Vision-language Models for Generalized Few-shot Semantic Segmentation** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Probabilistic_Prototype_Calibration_of_Vision-language_Models_for_Generalized_Few-shot_Semantic_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **R-TPT: Improving Adversarial Robustness of Vision-Language Models through Test-Time Prompt Tuning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Sheng_R-TPT_Improving_Adversarial_Robustness_of_Vision-Language_Models_through_Test-Time_Prompt_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **Revisiting Backdoor Attacks against Large Vision-Language Models from Domain Shift** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Liang_Revisiting_Backdoor_Attacks_against_Large_Vision-Language_Models_from_Domain_Shift_CVPR_2025_paper.html)] | — |
| 2025 | ICML | **Robust Multimodal Large Language Models Against Modality Conflict** | [[paper](https://proceedings.mlr.press/v267/zhang25dq.html)] | — |
| 2025 | NeurIPS | **Robust SuperAlignment: Weak-to-Strong Robustness Generalization for Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1a87980b9853e84dfb295855b425c262-Abstract-Conference.html)] | — |
| 2025 | ICCV | **Robustifying Zero-Shot Vision Language Models by Subspaces Alignment** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Dong_Robustifying_Zero-Shot_Vision_Language_Models_by_Subspaces_Alignment_ICCV_2025_paper.html)] | — |
| 2025 | NeurIPS | **RobustMerge: Parameter-Efficient Model Merging for MLLMs with Direction Robustness** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/67101f97dc23fcc10346091181fff6cb-Abstract-Conference.html)] | — |
| 2025 | NeurIPS | **Safe + Safe = Unsafe? Exploring How Safe Images Can Be Exploited to Jailbreak Large Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/903ceb0ed2d5ceec6e2c9b317b6c54a8-Abstract-Conference.html)] | — |
| 2025 | ACL | **SafeEraser: Enhancing Safety in Multimodal Large Language Models through Multimodal Machine Unlearning** | [[paper](https://aclanthology.org/2025.findings-acl.731/)] | — |
| 2025 | NeurIPS | **SafePTR: Token-Level Jailbreak Defense in Multimodal LLMs via Prune-then-Restore Mechanism** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/53f1c3ec5df814b5aabe9ae88a29bb49-Abstract-Conference.html)] | — |
| 2025 | ICCV | **SAUCE: Selective Concept Unlearning in Vision-Language Models with Sparse Autoencoders** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Geng_SAUCE_Selective_Concept_Unlearning_in_Vision-Language_Models_with_Sparse_Autoencoders_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **SceneTAP: Scene-Coherent Typographic Adversarial Planner against Vision-Language Models in Real-World Environments** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Cao_SceneTAP_Scene-Coherent_Typographic_Adversarial_Planner_against_Vision-Language_Models_in_Real-World_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **SEA: Low-Resource Safety Alignment for Multimodal Large Language Models via Synthetic Embeddings** | [[paper](https://aclanthology.org/2025.acl-long.1212/)] | — |
| 2025 | EMNLP | **Seeing is Believing, but How Much? A Comprehensive Analysis of Verbalized Calibration in Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.74/)] | — |
| 2025 | ACL | **Shadow-Activated Backdoor Attacks on Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.248/)] | — |
| 2025 | ICCV | **Social Debiasing for Fair Multi-modal LLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Cheng_Social_Debiasing_for_Fair_Multi-modal_LLMs_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **SteerVLM: Robust Model Control through Lightweight Activation Steering for Vision Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1285/)] | — |
| 2025 | CVPR | **STING-BEE: Towards Vision-Language Model for Real-World X-ray Baggage Security Inspection** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Velayudhan_STING-BEE_Towards_Vision-Language_Model_for_Real-World_X-ray_Baggage_Security_Inspection_CVPR_2025_paper.html)] | — |
| 2025 | EMNLP | **SUA: Stealthy Multimodal Large Language Model Unlearning Attack** | [[paper](https://aclanthology.org/2025.emnlp-main.565/)] | — |
| 2025 | EMNLP | **SURE: Safety Understanding and Reasoning Enhancement for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.384/)] | — |
| 2025 | EMNLP | **The Role of Model Confidence on Bias Effects in Measured Uncertainties for Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1104/)] | — |
| 2025 | EMNLP | **The Security Threat of Compressed Projectors in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.1111/)] | — |
| 2025 | NeurIPS | **Towards Visualization-of-Thought Jailbreak Attack against Large Visual Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/64365cafdbd0cb49c442edc02efda40d-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **Tracing Training Footprints: A Calibration Approach for Membership Inference Attacks Against Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.931/)] | — |
| 2025 | ICLR | **Tracking the Copyright of Large Vision-Language Models through Parameter Learning Adversarial Images** | [[paper](https://iclr.cc/virtual/2025/poster/30074)] | — |
| 2025 | NeurIPS | **TRoVe: Discovering Error-Inducing Static Feature Biases in Temporal Vision-Language Models** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0e5350bd0b367b340d706e475d2cffa7-Abstract-Conference.html)] | — |
| 2025 | ICML | **TRUST-VLM: Thorough Red-Teaming for Uncovering Safety Threats in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/chen25au.html)] | — |
| 2025 | ICLR | **Two Effects, One Trigger: On the Modality Gap, Object Bias, and Information Imbalance in Contrastive Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27997)] | — |
| 2025 | ICML | **Understanding and Mitigating Miscalibration in Prompt Tuning for Vision-Language Models** | [[paper](https://proceedings.mlr.press/v267/wang25bd.html)] | — |
| 2025 | NeurIPS | **Understanding and Rectifying Safety Perception Distortion in VLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a627b9468c319c13a70b7c2fb8df65a3-Abstract-Conference.html)] | — |
| 2025 | ACL | **Unraveling and Mitigating Safety Alignment Degradation of Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.186/)] | — |
| 2025 | ACL | **Unveiling Privacy Risks in Multi-modal Large Language Models: Task-specific Vulnerabilities and Mitigation Challenges** | [[paper](https://aclanthology.org/2025.findings-acl.237/)] | — |
| 2025 | EMNLP | **VisBias: Measuring Explicit and Implicit Social Biases in Vision Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.908/)] | — |
| 2025 | EMNLP | **VisCRA: A Visual Chain Reasoning Attack for Jailbreaking Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.312/)] | — |
| 2025 | ICML | **Visual Attention Never Fades: Selective Progressive Attention ReCalibration for Detailed Image Captioning in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/jung25c.html)] | — |
| 2025 | EMNLP | **Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection** | [[paper](https://aclanthology.org/2025.emnlp-main.487/)] | — |
| 2025 | ACL | **VLMInferSlow: Evaluating the Efficiency Robustness of Large Vision-Language Models as a Service** | [[paper](https://aclanthology.org/2025.acl-long.781/)] | — |
| 2025 | ACL | **VSCBench: Bridging the Gap in Vision-Language Model Safety Calibration** | [[paper](https://aclanthology.org/2025.findings-acl.158/)] | — |
| 2025 | ICML | **Watch Out Your Album! On the Inadvertent Privacy Memorization in Multi-Modal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/ju25a.html)] | — |
| 2025 | EMNLP | **Watermarking for Factuality: Guiding Vision-Language Models Toward Truth via Tri-layer Contrastive Decoding** | [[paper](https://aclanthology.org/2025.findings-emnlp.444/)] | — |
| 2025 | ICML | **WMarkGPT: Watermarked Image Understanding via Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/tan25f.html)] | — |
| 2024 | EMNLP | **A Unified Framework and Dataset for Assessing Societal Bias in Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.66/)] | — |
| 2024 | ECCV | **Adversarial Prompt Tuning for Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/368)] | — |
| 2024 | EMNLP | **BiasDora: Exploring Hidden Biased Associations in Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.611/)] | — |
| 2024 | EMNLP | **Cross-modality Information Check for Detecting Jailbreaking in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.803/)] | — |
| 2024 | ECCV | **Eyes Closed, Safety On: Protecting Multimodal LLMs via Image-to-Text Transformation** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1496)] | — |
| 2024 | EMNLP | **From LLMs to MLLMs: Exploring the Landscape of Multimodal Jailbreaking** | [[paper](https://aclanthology.org/2024.emnlp-main.973/)] | — |
| 2024 | EMNLP | **Granular Privacy Control for Geolocation with Vision Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.957/)] | — |
| 2024 | ECCV | **Images are Achilles' Heel of Alignment: Exploiting Visual Vulnerabilities for Jailbreaking Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2343)] | — |
| 2024 | EMNLP | **Images Speak Louder than Words: Understanding and Mitigating Bias in Vision-Language Model from a Causal Mediation Perspective** | [[paper](https://aclanthology.org/2024.emnlp-main.878/)] | — |
| 2024 | EMNLP | **Improving Adversarial Robustness in Vision-Language Models with Architecture and Prompt Design** | [[paper](https://aclanthology.org/2024.findings-emnlp.990/)] | — |
| 2024 | EMNLP | **Light-weight Fine-tuning Method for Defending Adversarial Noise in Pre-trained Medical Vision-Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.633/)] | — |
| 2024 | ECCV | **MarvelOVD: Marrying Object Recognition and Vision-Language Models for Robust Open-Vocabulary Object Detection** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1137)] | — |
| 2024 | EMNLP | **MLLM-Protector: Ensuring MLLM’s Safety without Hurting Performance** | [[paper](https://aclanthology.org/2024.emnlp-main.895/)] | — |
| 2024 | ECCV | **MM-SafetyBench: A Benchmark for Safety Evaluation of Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1856)] | — |
| 2024 | EMNLP | **ModSCAN: Measuring Stereotypical Bias in Large Vision-Language Models from Vision and Language Modalities** | [[paper](https://aclanthology.org/2024.emnlp-main.713/)] | — |
| 2024 | EMNLP | **Predicate Debiasing in Vision-Language Models Integration for Scene Graph Generation Enhancement** | [[paper](https://aclanthology.org/2024.emnlp-main.97/)] | — |
| 2024 | EMNLP | **Quantifying and Mitigating Unimodal Biases in Multimodal Large Language Models: A Causal Perspective** | [[paper](https://aclanthology.org/2024.findings-emnlp.960/)] | — |
| 2024 | ECCV | **Robust Calibration of Large Vision-Language Adapters** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1187)] | — |
| 2024 | EMNLP | **The Instinctive Bias: Spurious Images lead to Illusion in MLLMs** | [[paper](https://aclanthology.org/2024.emnlp-main.904/)] | — |
| 2024 | ECCV | **TrojVLM: Backdoor Attack Against Vision Language Models** | [[paper](https://eccv.ecva.net/virtual/2024/poster/2600)] | — |
| 2024 | EMNLP | **Unraveling the Truth: Do VLMs really Understand Charts? A Deep Dive into Consistency and Robustness** | [[paper](https://aclanthology.org/2024.findings-emnlp.973/)] | — |

### Evaluation and Benchmarks
_(372 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | ECCV | **360° Image Perception with MLLMs: A Comprehensive Benchmark and a Training-Free Method** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4124)] | — |
| 2026 | NeurIPS | **A systematic evaluation of vision-language models for observational astronomical reasoning tasks** | [[paper](https://neurips.cc/virtual/2026/poster/139292)] | — |
| 2026 | NeurIPS | **AdShot: Benchmarking Multimodal Large Language Models for Video Advertisement Clipping** | [[paper](https://neurips.cc/virtual/2026/poster/139508)] [[code](https://github.com/ostadabbas/Adshot)] | — |
| 2026 | ACL | **Almieyar-Oryx-BloomBench: A Bilingual Multimodal Benchmark for Cognitively Informed Evaluation of Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1416/)] | — |
| 2026 | ICLR | **An Open-Ended Benchmark and Formal Framework for Adjuvant Research with MLLM** | [[paper](https://iclr.cc/virtual/2026/poster/10007541)] | — |
| 2026 | ACL | **Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1119/)] | — |
| 2026 | NeurIPS | **AtariBench: Evaluating Spatiotemporal Reasoning of Vision-Language Models in Atari Gameplay** | [[paper](https://neurips.cc/virtual/2026/poster/139638)] | — |
| 2026 | ACL | **AutoJudger: An Agent-Driven Framework for Efficient Benchmarking of MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.685/)] | — |
| 2026 | CVPR | **AV-Reasoner: Improving and Benchmarking Clue-Grounded Audio-Visual Counting for MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_AV-Reasoner_Improving_and_Benchmarking_Clue-Grounded_Audio-Visual_Counting_for_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Benchmarking and Enhancing VLM for Compressed Image Understanding** | [[paper](https://proceedings.mlr.press/v306/zhang26hb.html)] | — |
| 2026 | ACL | **Benchmarking Egocentric Clinical Intent Understanding Capability for Medical Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1228/)] | — |
| 2026 | ACL | **Benchmarking Large Vision-Language Models on CFMME: A Comprehensive Chinese Financial Multimodal Evaluation Dataset** | [[paper](https://aclanthology.org/2026.acl-long.1000/)] | — |
| 2026 | ICLR | **Benchmarking Large Vision-Language Models on Fine-Grained Image Tasks: A Comprehensive Evaluation** | [[paper](https://iclr.cc/virtual/2026/poster/10008496)] | — |
| 2026 | ECCV | **Benchmarking MLLMs on Mistake Recognition and Explanation in Single-Step Components of Cooking** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5187)] | — |
| 2026 | ECCV | **Benchmarking Vision-Language Models for Microscopic Plant Image Understanding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4108)] | — |
| 2026 | ACL | **Benchmarking Vision-Language Models on Chinese Ancient Documents: From OCR to Knowledge Reasoning** | [[paper](https://aclanthology.org/2026.findings-acl.1438/)] | — |
| 2026 | NeurIPS | **Beyond Bag-of-Words: Diagnosing Compositional Binding Failures in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139620)] | — |
| 2026 | NeurIPS | **Beyond Proxy Metrics: MLLMs as Human Surrogates for Explainable AI Evaluation** | [[paper](https://neurips.cc/virtual/2026/poster/152905)] [[code](https://github.com/EoinKenny/MLLM_Human_Surrogates)] | — |
| 2026 | ACL | **Beyond Ranking: Fine-Grained Diagnostics and Self-Improvement for MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.932/)] | — |
| 2026 | ACL | **Beyond Screenshots: Evaluating VLMs’ Understanding of UI Animations** | [[paper](https://aclanthology.org/2026.findings-acl.629/)] | — |
| 2026 | EMNLP | **Beyond Seeing: Evaluating Multimodal LLMs on Tool-Enabled Image Perception, Transformation, and Reasoning** | [[paper](https://aclanthology.org/2026.emnlp-main.1711/)] | — |
| 2026 | ACL | **Beyond Single View: A Comprehensive Benchmark for Medical Multimodal Large Language Models on Multi-Image Understanding** | [[paper](https://aclanthology.org/2026.acl-long.1263/)] | — |
| 2026 | EMNLP | **Beyond the Current Observation: Evaluating Multimodal Large Language Models in Controllable Non-Markov Games** | [[paper](https://aclanthology.org/2026.emnlp-main.1587/)] | — |
| 2026 | ACL | **BoYaEval: Evaluating Multimodal Large Language Models on Understanding Ancient Chinese Musical Scores** | [[paper](https://aclanthology.org/2026.acl-long.997/)] | — |
| 2026 | EMNLP | **Can MLLMs Read the Room? A Multimodal Benchmark for Assessing Deception in Multi-Party Social Interactions** | [[paper](https://aclanthology.org/2026.emnlp-main.905/)] | — |
| 2026 | ACL | **Can MLLMs Reason Beyond Language? VisReason: A Comprehensive Benchmark for Vision-Centric Reasoning** | [[paper](https://aclanthology.org/2026.findings-acl.1996/)] | — |
| 2026 | CVPR | **CapNav: Benchmarking Vision Language Models on Capability-conditioned Indoor Navigation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Su_CapNav_Benchmarking_Vision_Language_Models_on_Capability-conditioned_Indoor_Navigation_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **CardioLens: Revealing the Clinical Reality Gap of MLLMs via Multi-Sequence Cardiac MRI Evaluations** | [[paper](https://neurips.cc/virtual/2026/poster/139679)] | — |
| 2026 | NeurIPS | **Castle-in-the-Air: Probing the Foundational Visual Deficits of MLLMs via Bottom-Up Cognitive Factors** | [[paper](https://neurips.cc/virtual/2026/poster/139489)] | — |
| 2026 | EMNLP | **Causal Probing for Internal Visual Representations in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.209/)] | — |
| 2026 | ACL | **CCTVBench: Contrastive Consistency Traffic VideoQA Benchmark for Multimodal LLMs** | [[paper](https://aclanthology.org/2026.findings-acl.1089/)] | — |
| 2026 | EMNLP | **Chartographer: Counterfactual Chart Generation for Evaluating Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.580/)] | — |
| 2026 | ICLR | **Children's Intelligence Tests Pose Challenges for MLLMs? KidGym: A 2D Grid-Based Reasoning Benchmark for MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010366)] | — |
| 2026 | ICLR | **CircuitSense: A Hierarchical MLLM Benchmark Bridging Visual Comprehension and Symbolic Reasoning in Engineering Design Process** | [[paper](https://iclr.cc/virtual/2026/poster/10009063)] | — |
| 2026 | ACL | **CityCube: Benchmarking Cross-view Spatial Reasoning on Vision-Language Models in Urban Environments** | [[paper](https://aclanthology.org/2026.acl-long.416/)] | — |
| 2026 | ICLR | **CityLens: Evaluating Large Vision-Language Models for Urban Socioeconomic Sensing** | [[paper](https://iclr.cc/virtual/2026/poster/10007741)] | — |
| 2026 | ECCV | **Clinical Cognition Alignment for Gastrointestinal Diagnosis with Multimodal LLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4616)] | — |
| 2026 | CVPR | **CMR-RD: Long-Tailed Adaptive VLM for Explainable CMR Diagnosis** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_CMR-RD_Long-Tailed_Adaptive_VLM_for_Explainable_CMR_Diagnosis_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **CNSL-bench: Benchmarking the Sign Language Understanding Capabilities of MLLMs on Chinese National Sign Language** | [[paper](https://aclanthology.org/2026.acl-long.1896/)] | — |
| 2026 | ACL | **ComicVQA: A Benchmark for Visual Reasoning in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.findings-acl.1268/)] | — |
| 2026 | NeurIPS | **CompJudge: Fine-Grained Comparative Evaluation using Multimodal LLM for Subject-Driven Generation** | [[paper](https://neurips.cc/virtual/2026/poster/148734)] | — |
| 2026 | NeurIPS | **Contextualized Evaluation of Vision Language Models through Dynamic Interviews** | [[paper](https://neurips.cc/virtual/2026/poster/138894)] | — |
| 2026 | ICML | **Criterion-Conditional In-Context Learning: Evaluating Criterion-Shift Adaptation in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/yang26cx.html)] | — |
| 2026 | CVPR | **CrossHOI-Bench: A Unified Benchmark for HOI Evaluation across Vision-Language Models and HOI-Specific Methods** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lei_CrossHOI-Bench_A_Unified_Benchmark_for_HOI_Evaluation_across_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Cube Bench: A Controlled Diagnostic for Spatial and Sequential Reasoning in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1259/)] | — |
| 2026 | ICLR | **Customizing Visual Emotion Evaluation for MLLMs: An Open-vocabulary, Multifaceted, and Scalable Approach** | [[paper](https://iclr.cc/virtual/2026/poster/10008411)] | — |
| 2026 | NeurIPS | **DDx-TRACE: A Benchmark for Medical Diagnostic Trajectories in VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/139550)] | — |
| 2026 | NeurIPS | **Diagnosing and Mitigating Modality Interference in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153711)] | — |
| 2026 | NeurIPS | **Diagnosing and Repairing Visual Collapse in Compact Medical Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/149438)] | — |
| 2026 | ACL | **Diagnosing Spatial Consistency across Perspectives and Viewpoints in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.1514/)] | — |
| 2026 | CVPR | **DiGraphHal-Bench: Evaluating Multimodal Large Language Models on Complex Directed Graphs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_DiGraphHal-Bench_Evaluating_Multimodal_Large_Language_Models_on_Complex_Directed_Graphs_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Diving-R1: Empowering Multimodal LLMs with Traceable Progressive Reasoning for Interpretable Diving Action Quality Assessment** | [[paper](https://neurips.cc/virtual/2026/poster/149978)] | — |
| 2026 | ACL | **DIXITWORLD: Evaluating Multimodal Abductive Reasoning in Vision-Language Models with Multi-Agent Dixit Gameplay** | [[paper](https://aclanthology.org/2026.acl-short.37/)] | — |
| 2026 | ACL | **Do MLLMs Capture How Interfaces Guide User Behavior? A Benchmark for Multimodal UI/UX Design Understanding** | [[paper](https://aclanthology.org/2026.acl-long.2049/)] | — |
| 2026 | ACL | **Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision** | [[paper](https://aclanthology.org/2026.findings-acl.838/)] | — |
| 2026 | CVPR | **Do Vision-Language Models Measure Up? Benchmarking Visual Measurement Reading with MeasureBench** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_Do_Vision-Language_Models_Measure_Up_Benchmarking_Visual_Measurement_Reading_with_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Do VLMs Perceive or Recall? Probing Visual Perception vs. Memory with Classic Visual Illusions** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Do_VLMs_Perceive_or_Recall_Probing_Visual_Perception_vs._Memory_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Doc-PP: Document Policy Preservation Benchmark for Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.832/)] | — |
| 2026 | NeurIPS | **DriveHierarchy: A Benchmark for Diagnosing VLM Driving Capabilities from Open-Loop Understanding to Closed-Loop Execution** | [[paper](https://neurips.cc/virtual/2026/poster/139730)] [[code](https://github.com/PerfectXu88/DriveHierarchy)] | — |
| 2026 | NeurIPS | **DriveSpatial: A Benchmark for Spatiotemporal Intelligence in VLMs for Autonomous Driving** | [[paper](https://neurips.cc/virtual/2026/poster/139711)] | — |
| 2026 | ICML | **E-VAds: An E-commerce Short Videos Understanding Benchmark for MLLMs** | [[paper](https://proceedings.mlr.press/v306/liu26ba.html)] | — |
| 2026 | NeurIPS | **EditJudge-Bench: Auditing VLM Image-Edit Judges with Synthetic Ground Truth** | [[paper](https://neurips.cc/virtual/2026/poster/139200)] | — |
| 2026 | ACL | **EDU-CIRCUIT-HW: Evaluating Multimodal Large Language Models on Real-World University-Level STEM Student Handwritten Solutions** | [[paper](https://aclanthology.org/2026.findings-acl.751/)] | — |
| 2026 | ACL | **EduMARS: Can Vision-Language Models Grade Like Teachers? Benchmarking Multimodal, Rubric-Based Assessment on Chinese K-12 Answers** | [[paper](https://aclanthology.org/2026.findings-acl.466/)] | — |
| 2026 | EMNLP | **EgoArgus: Benchmarking VLMs as Situational Assistants for Modality-Grounded User Supports** | [[paper](https://aclanthology.org/2026.emnlp-main.1016/)] | — |
| 2026 | CVPR | **EgoProx: Evaluating MLLMs on Egocentric 3D Proximity Reasoning Across a Cognitive Hierarchy** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_EgoProx_Evaluating_MLLMs_on_Egocentric_3D_Proximity_Reasoning_Across_a_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **EmbedCopilot: Evaluating Vision-Language Models for Hardware-Aware Embedded System Development** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5157)] | — |
| 2026 | ACL | **EmoMM: Benchmarking and Steering MLLM for Multimodal Emotion Recognition under Conflict and Missingness** | [[paper](https://aclanthology.org/2026.findings-acl.1018/)] | — |
| 2026 | CVPR | **ENC-Bench: A Benchmark for Evaluating Multimodal Large Language Models in Electronic Navigational Chart Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_ENC-Bench_A_Benchmark_for_Evaluating_Multimodal_Large_Language_Models_in_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **EpiCurveBench: Evaluating VLMs on Epidemic Curve Digitization** | [[paper](https://aclanthology.org/2026.emnlp-main.1409/)] | — |
| 2026 | ICML | **ERGeoBench: A Comprehensive Benchmark for Embodied Reasoning and Geo-localization in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/xue26j.html)] | — |
| 2026 | ACL | **ErrorRadar: Benchmarking Complex Mathematical Reasoning of Multimodal Large Language Models Via Error Detection** | [[paper](https://aclanthology.org/2026.findings-acl.1217/)] | — |
| 2026 | ECCV | **Evaluating and Enhancing Negation Comprehension in Remote Sensing MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3870)] | — |
| 2026 | ICML | **Evaluating and Steering Modality Preferences in Multi-modal LLMs** | [[paper](https://proceedings.mlr.press/v306/zhang26ed.html)] | — |
| 2026 | ECCV | **Evaluating and Understanding Model Editing for Medical Vision Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5932)] | — |
| 2026 | ACL | **Evaluating Large Vision Language Models on Bangla Medical Visual Question Answering** | [[paper](https://aclanthology.org/2026.findings-acl.1862/)] | — |
| 2026 | CVPR | **Explore with Long-term Memory: A Benchmark and Multimodal LLM-based Reinforcement Learning Framework for Embodied Exploration** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Explore_with_Long-term_Memory_A_Benchmark_and_Multimodal_LLM-based_Reinforcement_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Eyes on VLM: Benchmarking Gaze Following and Social Gaze Prediction in Vision Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139675)] | — |
| 2026 | ACL | **FAER: Benchmarking VLMs for Failure-Aware Embodied Reasoning** | [[paper](https://aclanthology.org/2026.findings-acl.948/)] | — |
| 2026 | EMNLP | **FBHM: Functional Benchmarking and Steering of VLMs for Hateful Meme Detection** | [[paper](https://aclanthology.org/2026.emnlp-main.1596/)] | — |
| 2026 | ICLR | **FETAL-GAUGE: A BENCHMARK FOR ASSESSING VISION-LANGUAGE MODELS IN FETAL ULTRASOUND** | [[paper](https://iclr.cc/virtual/2026/poster/10011051)] | — |
| 2026 | ACL | **Fico: Evaluating Vision-Language Models under Visual Fidelity and Compression at Scale** | [[paper](https://aclanthology.org/2026.findings-acl.1758/)] | — |
| 2026 | ACL | **FinChart-Bench: Benchmarking Financial Chart Comprehension in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.615/)] | — |
| 2026 | ECCV | **Finding Highlight Images In Your Albums:From Benchmark To MLLM** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5026)] | — |
| 2026 | CVPR | **Flat-Pack Bench: Evaluating Spatio-Temporal Understanding in Large Vision-Language Models through Furniture Assembly** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chetan_Flat-Pack_Bench_Evaluating_Spatio-Temporal_Understanding_in_Large_Vision-Language_Models_through_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **Flattery in Motion: Benchmarking and Analyzing Sycophancy in Video-LLMs** | [[paper](https://aclanthology.org/2026.acl-long.369/)] | — |
| 2026 | ICLR | **FlowGen: Synthesizing Diverse Flowcharts to Enhance and Benchmark MLLM Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10006874)] | — |
| 2026 | NeurIPS | **FOCUS: Benchmarking Retinal Model Generalization from Foundation Vision Encoders to Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/139808)] | — |
| 2026 | EMNLP | **FPCO-Dialog: A Multi-Turn False-Premise Benchmark for Correction and Cooperation in Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.286/)] | — |
| 2026 | ICLR | **FRIEDA: Benchmarking Multi-Step Cartographic Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10009592)] | — |
| 2026 | NeurIPS | **From Finding to Linking: Benchmarking and Advancing Cross-Long-Video Reasoning for Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/148946)] | — |
| 2026 | ECCV | **From Macro to Micro: Benchmarking Microscopic Spatial Intelligence on Molecules via Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5210)] | — |
| 2026 | ECCV | **From Masks to Pixels and Meaning: A New Taxonomy, Benchmark and Metrics for VLM Image Tampering** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4738)] | — |
| 2026 | ACL | **From Mimesis to Metamorphosis: Evolving VLM Judges via In-Context Comparing and Knowledge Internalization** | [[paper](https://aclanthology.org/2026.findings-acl.631/)] | — |
| 2026 | ACL | **From Recognition to Reasoning: Benchmarking and Enhancing MLLMs on Real-World Receipt Document Understanding** | [[paper](https://aclanthology.org/2026.acl-long.2135/)] | — |
| 2026 | EMNLP | **FullFront: Benchmarking MLLMs Across the Full Front-End Engineering Workflow** | [[paper](https://aclanthology.org/2026.emnlp-main.1358/)] | — |
| 2026 | ICML | **FutureOmni: Evaluating Future Forecasting from Omni-Modal Context for Multimodal LLMs** | [[paper](https://proceedings.mlr.press/v306/chen26ad.html)] | — |
| 2026 | CVPR | **Gastric-X: A Multimodal Multi-Phase Benchmark Dataset for Advancing Vision-Language Models in Gastric Cancer Analysis** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Gastric-X_A_Multimodal_Multi-Phase_Benchmark_Dataset_for_Advancing_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **GeoArena: Evaluating Open-World Geographic Reasoning in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.956/)] | — |
| 2026 | ACL | **GeoLaux: A Benchmark for Evaluating MLLMs’ Geometry Performance on Long-Step Problems Requiring Auxiliary Lines** | [[paper](https://aclanthology.org/2026.acl-long.1137/)] | — |
| 2026 | ICML | **GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/xing26f.html)] | — |
| 2026 | ECCV | **GradingBench: Evaluating End-to-End Compositional Reasoning of MLLMs for Automated Exam Grading** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4168)] | — |
| 2026 | EMNLP | **GraphVerse: A Comprehensive Visual Graph Reasoning Benchmark for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.1989/)] | — |
| 2026 | CVPR | **GraphVLM: Benchmarking Vision Language Models for Multimodal Graph Learning** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_GraphVLM_Benchmarking_Vision_Language_Models_for_Multimodal_Graph_Learning_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **GridProbe: Posterior-Probing for Adaptive Test-Time Compute in Long-Video VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/149994)] [[code](https://github.com/mohammad2012191/GridProbe)] | — |
| 2026 | CVPR | **GroundingME: Exposing the Visual Grounding Gap in MLLMs through Multi-Dimensional Evaluation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_GroundingME_Exposing_the_Visual_Grounding_Gap_in_MLLMs_through_Multi-Dimensional_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **GroupToM-Bench: Benchmarking Group Theory of Mind and Nonlinear Social Emergence in MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.1859/)] | — |
| 2026 | ICLR | **GTR-Bench: Evaluating Geo-Temporal Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008302)] | — |
| 2026 | CVPR | **HDR-VLM: HDR-Domain Adaptation of VLMs and Preference-Aligned Quality Assessment for HDR Video Color Grading** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yuan_HDR-VLM_HDR-Domain_Adaptation_of_VLMs_and_Preference-Aligned_Quality_Assessment_for_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **How Far Are Vision-Language Models from Constructing the Real World? A Benchmark for Physical Generative Reasoning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3659)] | — |
| 2026 | ICLR | **HSSBench: Benchmarking Humanities and Social Sciences Ability for Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007963)] | — |
| 2026 | ICLR | **Human-MME: A Holistic Evaluation Benchmark for Human-Centric Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011523)] | — |
| 2026 | ICLR | **HumanPCR: Probing MLLM Capabilities in Diverse Human-Centric Scenes** | [[paper](https://iclr.cc/virtual/2026/poster/10010341)] | — |
| 2026 | CVPR | **HumanVBench: Probing Human-Centric Video Understanding in MLLMs with Automatically Synthesized Benchmarks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_HumanVBench_Probing_Human-Centric_Video_Understanding_in_MLLMs_with_Automatically_Synthesized_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **HyperGVL: Benchmarking and Improving Large Vision-Language Models in Hypergraph Understanding and Reasoning** | [[paper](https://aclanthology.org/2026.emnlp-main.1901/)] | — |
| 2026 | CVPR | **IF-Bench: Benchmarking and Enhancing MLLMs for Infrared Images with Generative Visual Prompting** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_IF-Bench_Benchmarking_and_Enhancing_MLLMs_for_Infrared_Images_with_Generative_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **IndicVisionBench: Benchmarking Cultural and Multilingual Understanding in VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010008)] | — |
| 2026 | NeurIPS | **IPIBench: Evaluating Interactive Proactive Intelligence of MLLMs under Continuous Streams** | [[paper](https://neurips.cc/virtual/2026/poster/139049)] | — |
| 2026 | CVPR | **Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **IV-Bench: A Benchmark for Image-Grounded Video Perception and Reasoning in Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10011625)] | — |
| 2026 | NeurIPS | **JMed48k: A Multi-Profession Japanese Medical Licensing Benchmark for Vision-Language Model Evaluation** | [[paper](https://neurips.cc/virtual/2026/poster/139030)] | — |
| 2026 | ACL | **K-GIP: Diagnosing Logical Fractures in Large Vision-Language Models via Verification Scene Graphs and Sequential Pruning** | [[paper](https://aclanthology.org/2026.findings-acl.497/)] | — |
| 2026 | ICLR | **K-Sort Eval: Efficient Preference Evaluation for Visual Generation via Corrected VLM-as-a-Judge** | [[paper](https://iclr.cc/virtual/2026/poster/10007134)] | — |
| 2026 | NeurIPS | **K9-Bench: Evaluating Multimodal LLMs on Canine-Centric Videos** | [[paper](https://neurips.cc/virtual/2026/poster/139544)] | — |
| 2026 | ICML | **Less Precise Can Be More Reliable: A Systematic Evaluation of Quantization’s Impact on VLMs Beyond Accuracy** | [[paper](https://proceedings.mlr.press/v306/bouguerra26a.html)] | — |
| 2026 | ICLR | **LLaVAction: evaluating and training multi-modal large language models for action understanding** | [[paper](https://iclr.cc/virtual/2026/poster/10007332)] | — |
| 2026 | ECCV | **LongVQUBench: Benchmarking Long-Term Video Quality Understanding of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3592)] | — |
| 2026 | NeurIPS | **Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild** | [[paper](https://neurips.cc/virtual/2026/poster/139093)] | — |
| 2026 | ICLR | **M3CoTBench: Benchmark Chain-of-Thought of MLLMs in Medical Image Understanding** | [[paper](https://iclr.cc/virtual/2026/poster/10009430)] | — |
| 2026 | ACL | **MagicBench: Diagnosing Visual Agency Loss and Semantic Dependency in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.acl-long.1314/)] | — |
| 2026 | ACL | **MathSight: A Benchmark Exploring Have Vision-Language Models Really Seen in University-Level Mathematical Reasoning?** | [[paper](https://aclanthology.org/2026.acl-long.2198/)] | — |
| 2026 | ICLR | **Measure Twice, Cut Once: A Semantic-Oriented Approach to Video Temporal Localization with Video LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008438)] | — |
| 2026 | NeurIPS | **Measuring Cross-Modal Synergy: A Benchmark for VLM Explainability** | [[paper](https://neurips.cc/virtual/2026/poster/139418)] | — |
| 2026 | ICML | **MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding** | [[paper](https://proceedings.mlr.press/v306/kou26c.html)] | — |
| 2026 | ACL | **MedLayBench-V: A Large-Scale Benchmark for Expert-Lay Semantic Alignment in Medical Vision Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.914/)] | — |
| 2026 | ECCV | **MedQ-Deg: A Multidimensional Benchmark for Evaluating MLLMs Across Medical Image Quality Degradations** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3619)] | — |
| 2026 | ACL | **MEDSYN: Benchmarking Multi-EviDence SYNthesis in Complex Clinical Cases for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.1183/)] | — |
| 2026 | CVPR | **MedTVT-R1: A Multimodal LLM Empowering Medical Reasoning and Diagnosis** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_MedTVT-R1_A_Multimodal_LLM_Empowering_Medical_Reasoning_and_Diagnosis_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **MedVIGIL: Evaluating Trustworthy Medical VLMs Under Broken Visual Evidence** | [[paper](https://neurips.cc/virtual/2026/poster/139346)] | — |
| 2026 | EMNLP | **MeetingToM: Evaluating Multimodal LLMs on Theory-of-Mind Reasoning in Multi-Party Meetings** | [[paper](https://aclanthology.org/2026.emnlp-main.586/)] | — |
| 2026 | ACL | **Mem-Gallery: Benchmarking Multimodal Long-Term Conversational Memory for MLLM Agents** | [[paper](https://aclanthology.org/2026.acl-long.1892/)] | — |
| 2026 | ACL | **Mind’s Eye: A Benchmark of Visual Abstraction, Transformation and Composition for Multimodal LLMs** | [[paper](https://aclanthology.org/2026.acl-long.2124/)] | — |
| 2026 | EMNLP | **MineExplorer: Evaluating Open-World Exploration of MLLM Agents in Minecraft** | [[paper](https://aclanthology.org/2026.emnlp-main.374/)] | — |
| 2026 | ACL | **MirrorQA: Benchmarking Multimodal LLMs on Mirror-Orientation Reasoning** | [[paper](https://aclanthology.org/2026.acl-long.1879/)] | — |
| 2026 | NeurIPS | **Mixture of Probes: Learning with Privileged Modalities in Multimodal LLMs Through Probing** | [[paper](https://neurips.cc/virtual/2026/poster/152647)] | — |
| 2026 | NeurIPS | **MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing** | [[paper](https://neurips.cc/virtual/2026/poster/139518)] [[code](https://github.com/ZeqinYu/MLLM-Edit)] | — |
| 2026 | NeurIPS | **MM-SCALE: Evaluating Evidence-Grounded Moral Judgment in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139031)] | — |
| 2026 | ECCV | **MMBU: A Massive Multi-modal Biomedical Understanding Benchmark to Probe the Perception Capabilities of Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4567)] | — |
| 2026 | EMNLP | **MMDS-Bench: Benchmarking Multimodal Large Language Models on Dynamic Stance in Social Media Interactions** | [[paper](https://aclanthology.org/2026.emnlp-main.1165/)] | — |
| 2026 | ICLR | **MME-Emotion: A Holistic Evaluation Benchmark for Emotional Intelligence in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007409)] | — |
| 2026 | ICML | **MME-Reasoning: A Broad-Spectrum Benchmark for Evaluating Logical Reasoning in MLLMs** | [[paper](https://proceedings.mlr.press/v306/yuan26f.html)] | — |
| 2026 | ACL | **MMErroR: A Benchmark for Erroneous Reasoning in Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.2083/)] | — |
| 2026 | ECCV | **MMR-Bench: A Comprehensive Benchmark for Multimodal LLM Routing** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5628)] | — |
| 2026 | ICML | **Model-Dowser: Data-Free Importance Probing to Mitigate Catastrophic Forgetting in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v306/hwang26g.html)] | — |
| 2026 | ICML | **MORALISE: A Structured Benchmark for Moral Alignment in Visual Language Models** | [[paper](https://proceedings.mlr.press/v306/lin26aa.html)] | — |
| 2026 | ACL | **MSEarth: A Multimodal Benchmark for Earth Science Phenomenon Discovery with MLLMs** | [[paper](https://aclanthology.org/2026.acl-long.239/)] | — |
| 2026 | ACL | **MT-Video-Bench: A Holistic Video Understanding Benchmark for Evaluating Multimodal LLMs in Multi-Turn Dialogues** | [[paper](https://aclanthology.org/2026.findings-acl.397/)] | — |
| 2026 | ECCV | **MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5663)] | — |
| 2026 | NeurIPS | **MVVBench: Benchmarking 4D Reasoning in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139519)] | — |
| 2026 | ICLR | **Not Search, But Scan: Benchmarking MLLMs on Scan-Oriented Academic Paper Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10010521)] | — |
| 2026 | ICLR | **OCR-Reasoning Benchmark: Unveiling the True Capabilities of MLLMs in Complex Text-Rich Image Reasoning** | [[paper](https://iclr.cc/virtual/2026/poster/10008722)] | — |
| 2026 | ACL | **OMIBench: Benchmarking Olympiad-Level Multi-Image Reasoning in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.acl-long.2090/)] | — |
| 2026 | ICLR | **OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10011350)] | — |
| 2026 | ICLR | **OmniVideoBench: Towards Audio-Visual Understanding Evaluation for Omni MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010256)] | — |
| 2026 | ECCV | **Open Your Eyes: Benchmarking the Detection of Fabricated Realities and Weaponized Ethics in VLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5888)] | — |
| 2026 | CVPR | **ORIC: Benchmarking Object Recognition under Contextual Incongruity in Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_ORIC_Benchmarking_Object_Recognition_under_Contextual_Incongruity_in_Large_Vision-Language_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.2374/)] | — |
| 2026 | ACL | **PAPERMIND: Benchmarking Agentic Reasoning and Critique over Scientific Papers in Multimodal LLMs** | [[paper](https://aclanthology.org/2026.findings-acl.508/)] | — |
| 2026 | ECCV | **PercepTax: Benchmarking Cross-Property Reasoning in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3591)] | — |
| 2026 | NeurIPS | **PhysVista: Benchmarking Physical Intelligence in VLMs via a Perception-Reasoning-Assessment Loop** | [[paper](https://neurips.cc/virtual/2026/poster/149059)] | — |
| 2026 | EMNLP | **PIVOTS-Bench: Evaluating Fine-Grained Interpersonal Relationship Reasoning in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.56/)] | — |
| 2026 | CVPR | **Pixels Don't Lie (But Your Detector Might): Bootstrapping MLLM-as-a-Judge for Trustworthy Deepfake Detection and Reasoning Supervision** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Kuckreja_Pixels_Dont_Lie_But_Your_Detector_Might_Bootstrapping_MLLM-as-a-Judge_for_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **PlotGen-Bench: Evaluating VLMs on Generating Visualization Code from Diverse Plots across Multiple Libraries** | [[paper](https://aclanthology.org/2026.findings-acl.1375/)] | — |
| 2026 | ACL | **POLYCHARTQA: Benchmarking Large Vision-Language Models with Multilingual Chart Question Answering** | [[paper](https://aclanthology.org/2026.acl-long.2043/)] | — |
| 2026 | EMNLP | **PopResume: Causal Fairness Evaluation of LLM/VLM Resume Screeners with Population-Representative Dataset** | [[paper](https://aclanthology.org/2026.emnlp-main.2/)] | — |
| 2026 | ECCV | **ProactiveBench: Benchmarking Proactiveness in Multimodal Large Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4434)] | — |
| 2026 | ICML | **Q-CLIP: Unleashing the Power of Vision-Language Models for Video Quality Assessment through Unified Cross-Modal Adaptation** | [[paper](https://proceedings.mlr.press/v306/mi26c.html)] | — |
| 2026 | CVPR | **R4-CGQA: Retrieval-based Vision Language Models for Computer Graphics Image Quality Assessment** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_R4-CGQA_Retrieval-based_Vision_Language_Models_for_Computer_Graphics_Image_Quality_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **ReactBench: A Benchmark for Topological Reasoning in MLLMs on Chemical Reaction Diagrams** | [[paper](https://aclanthology.org/2026.emnlp-main.597/)] | — |
| 2026 | EMNLP | **Real Images, Worse Judgments: Evaluating Vision-Language Models on Concreteness and Imagery** | [[paper](https://aclanthology.org/2026.emnlp-main.600/)] | — |
| 2026 | CVPR | **RealBirdID: Benchmarking Bird Species Identification in the Era of MLLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lawrence_RealBirdID_Benchmarking_Bird_Species_Identification_in_the_Era_of_MLLMs_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **Reinforcing Vision-Language Models for Image Quality Assessment with Grounding Process Rewards** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5542)] | — |
| 2026 | ICML | **ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning** | [[paper](https://proceedings.mlr.press/v306/zhang26o.html)] | — |
| 2026 | EMNLP | **RiskCueBench: Evaluating Vision Language Models for Anticipatory Risk Reasoning in Videos** | [[paper](https://aclanthology.org/2026.emnlp-main.2082/)] | — |
| 2026 | ICLR | **RIVER: A Real-Time Interaction Benchmark for Video LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10006620)] | — |
| 2026 | ECCV | **RoadBench: Benchmarking MLLMs on Fine-Grained Spatial Understanding and Reasoning under Urban Road Scenarios** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5365)] | — |
| 2026 | ECCV | **Robobench: A Comprehensive Evaluation Benchmark for Multimodal Large Language Models as Embodied Brain** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4213)] | — |
| 2026 | NeurIPS | **SALART-VQA: Diagnosing Whether VLMs Understand Salient Artifacts in Generated Images** | [[paper](https://neurips.cc/virtual/2026/poster/139139)] | — |
| 2026 | ECCV | **Same Person, Different Depiction: Counterfactual Evaluation of Vision-Language Models on Individuals with Limb Deficiencies** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3172)] | — |
| 2026 | ICLR | **Seeing Across Views: Benchmarking Spatial Reasoning of Vision-Language Models in Robotic Scenes** | [[paper](https://iclr.cc/virtual/2026/poster/10007872)] | — |
| 2026 | ICLR | **Seeing but Not Believing: Probing the Disconnect Between Visual Attention and Answer Correctness in VLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10010230)] | — |
| 2026 | EMNLP | **Seeing is Believing: Benchmarking and Mitigating the Interference of Language Priors on Visual Perception in MLLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1512/)] | — |
| 2026 | EMNLP | **Seeing is Believing? Evaluating Vision-Language Model Susceptibility in Agent-to-Agent Multimodal Persuasion** | [[paper](https://aclanthology.org/2026.emnlp-main.1064/)] | — |
| 2026 | ECCV | **Seeing Isn't Orienting: A Cognitively Grounded Hierarchical Benchmark for Object Orientation in MLLMs** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5553)] | — |
| 2026 | EMNLP | **Seeing What Is Actually There: PriVE-Bench and PriVE-Tools for Counterfactual Evaluation of Agentic Visual Evidence in VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.760/)] | — |
| 2026 | ACL | **Seek-and-Solve: Benchmarking MLLMs for Visual Clue-Driven Reasoning in Daily Scenarios** | [[paper](https://aclanthology.org/2026.findings-acl.760/)] | — |
| 2026 | ECCV | **SEERBench: A Spatial Ego-Exo Reasoning Benchmark for MLLMs with a Simple Yet Effective Baseline** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5109)] | — |
| 2026 | ICLR | **Self-Evolving Vision-Language Models for Image Quality Assessment via Voting and Ranking** | [[paper](https://iclr.cc/virtual/2026/poster/10010310)] | — |
| 2026 | NeurIPS | **SenseBench: A Benchmark for Remote Sensing Low-Level Visual Perception and Description in Large Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139610)] [[code](https://github.com/Zhong-Chenchen/SenseBench)] | — |
| 2026 | ACL | **ShredBench: Evaluating the Semantic Reasoning Capabilities of Multimodal LLMs in Document Reconstruction** | [[paper](https://aclanthology.org/2026.findings-acl.1135/)] | — |
| 2026 | EMNLP | **Signals Are Present, Predictions Fail: Probing Diagram Representations in Large Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.2689/)] | — |
| 2026 | ECCV | **Skin-R1: Clinical Knowledge-Guided Dermatological Diagnosis Using Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4291)] | — |
| 2026 | CVPR | **SO-Bench: A Structural Output Evaluation of Multimodal LLM** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Feng_SO-Bench_A_Structural_Output_Evaluation_of_Multimodal_LLM_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **SONIC-O1: A Real-World Benchmark for Evaluating Multimodal Large Language Models on Audio-Video Understanding** | [[paper](https://aclanthology.org/2026.emnlp-main.767/)] | — |
| 2026 | NeurIPS | **Sophon: A Procedural Diagnostic for Spatial Reasoning in Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/153057)] [[code](https://github.com/zgazak/sophon)] | — |
| 2026 | ICLR | **SpaCE-10: A Comprehensive Benchmark for Multimodal Large Language Models in Compositional Spatial Intelligence** | [[paper](https://iclr.cc/virtual/2026/poster/10010759)] | — |
| 2026 | ICLR | **Spatial-DISE: A Unified Benchmark for Evaluating Spatial Reasoning in Vision-Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10008617)] | — |
| 2026 | ICLR | **SpatialViz-Bench: A Cognitively-Grounded Benchmark for Diagnosing Spatial Visualization in MLLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10009748)] | — |
| 2026 | ICLR | **SportR: A Benchmark for Multimodal Large Language Model Reasoning in Sports** | [[paper](https://iclr.cc/virtual/2026/poster/10008511)] | — |
| 2026 | ECCV | **StarDojo: Benchmarking Open-Ended Behaviors of Agentic Multimodal LLMs in Production–Living Simulations with Stardew Valley** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5361)] | — |
| 2026 | CVPR | **Structural Graph Probing of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/He_Structural_Graph_Probing_of_Vision-Language_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **TCC-Bench: Benchmarking the Traditional Chinese Culture Understanding Capabilities of MLLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1219/)] | — |
| 2026 | NeurIPS | **TDBench: Benchmarking Vision Language Models on Top-Down Image Understanding** | [[paper](https://neurips.cc/virtual/2026/poster/139574)] | — |
| 2026 | NeurIPS | **TerraVis: Towards Evaluation of World-Grounded Visual Consistency in Text-to-Image Generation via MLLM Workflows** | [[paper](https://neurips.cc/virtual/2026/poster/139599)] [[code](https://github.com/ShyFoo/TerraVis)] | — |
| 2026 | ACL | **The Visual Iconicity Challenge: Evaluating Vision-Language Models on Sign Language Form–Meaning Mapping** | [[paper](https://aclanthology.org/2026.acl-long.1907/)] | — |
| 2026 | ICLR | **THEMIS: Towards Holistic Evaluation of MLLMs for Scientific Paper Fraud Forensics** | [[paper](https://iclr.cc/virtual/2026/poster/10006601)] | — |
| 2026 | EMNLP | **TimeBlind: A Spatio-Temporal Compositionality Benchmark for Video LLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1923/)] | — |
| 2026 | NeurIPS | **TokenSwap: Benchmarking and Reducing the Modality Gap in Multimodal LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/152684)] | — |
| 2026 | NeurIPS | **Towards Reliable VLM Judges: State-Conditional Invariance and Presentation-Aware Diagnostics** | [[paper](https://neurips.cc/virtual/2026/poster/139432)] | — |
| 2026 | ECCV | **Towards Trustworthy Dermatology MLLMs: A Benchmark and Multimodal Evaluator for Diagnostic Narratives** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4514)] | — |
| 2026 | NeurIPS | **Transfer Entropy as a Measure of Information Flow in VLMs and LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/151650)] | — |
| 2026 | NeurIPS | **TRIAD: Benchmarking Omni-Modal Ambiguity in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/139448)] | — |
| 2026 | CVPR | **Twin-T & TwintVQA: A Reliable Structure-Detail Separating VLM and a Comprehensive Benchmark for Chart and Table Tasks** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Bao_Twin-T__TwintVQA_A_Reliable_Structure-Detail_Separating_VLM_and_a_CVPR_2026_paper.html)] | — |
| 2026 | ICLR | **U2-BENCH: Benchmarking Large Vision-Language Models on Ultrasound Understanding** | [[paper](https://iclr.cc/virtual/2026/poster/10007874)] | — |
| 2026 | CVPR | **UARE: A Unified Vision-Language Model for Image Quality Assessment, Restoration, and Enhancement** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_UARE_A_Unified_Vision-Language_Model_for_Image_Quality_Assessment_Restoration_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **UI-Lens: Assessing General MLLMs' Potential to Automate UI Display Quality Assurance** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xiang_UI-Lens_Assessing_General_MLLMs_Potential_to_Automate_UI_Display_Quality_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **UNICBench: UNIfied Counting Benchmark for MLLM** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Rong_UNICBench_UNIfied_Counting_Benchmark_for_MLLM_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **V-MAGE: A Game Evaluation Framework for Assessing Vision-Centric Capabilities in Multimodal Large Language Models** | [[paper](https://aclanthology.org/2026.findings-acl.878/)] | — |
| 2026 | ICLR | **VaseVQA-3D: Benchmarking 3D VLMs on Ancient Greek Pottery** | [[paper](https://iclr.cc/virtual/2026/poster/10010021)] | — |
| 2026 | CVPR | **Venus: Benchmarking and Empowering Multimodal Large Language Models for Aesthetic Guidance and Cropping** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Du_Venus_Benchmarking_and_Empowering_Multimodal_Large_Language_Models_for_Aesthetic_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **VIABLE: A Visually Impaired Assistance Benchmark for VLM-as-a-Judge Evaluation** | [[paper](https://aclanthology.org/2026.emnlp-main.1523/)] | — |
| 2026 | ICLR | **VideoJudge: Bootstrapping Enables Scalable Supervision of MLLM-as-a-Judge for Video Understanding** | [[paper](https://iclr.cc/virtual/2026/poster/10011685)] | — |
| 2026 | ECCV | **ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3165)] | — |
| 2026 | NeurIPS | **VIGOR: Benchmarking Visual Rationale Correctness in Multimodal Large Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/138905)] | — |
| 2026 | NeurIPS | **VIPER: An Expert-Curated Benchmark for Vision-Language Models in Veterinary Pathology** | [[paper](https://neurips.cc/virtual/2026/poster/139742)] | — |
| 2026 | ECCV | **VisCoP: Visual Probing for Video Domain Adaptation of Vision Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3824)] | — |
| 2026 | CVPR | **VisRes Bench: On Evaluating the Visual Reasoning Capabilities of VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tortei_VisRes_Bench_On_Evaluating_the_Visual_Reasoning_Capabilities_of_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ACL | **VisTW: Benchmarking Vision-Language Models for Taiwanese Mandarin in Taiwan** | [[paper](https://aclanthology.org/2026.findings-acl.1830/)] | — |
| 2026 | CVPR | **VisualOverload: Probing Visual Understanding of VLMs in Really Dense Scenes** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Gavrikov_VisualOverload_Probing_Visual_Understanding_of_VLMs_in_Really_Dense_Scenes_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **VisualWorldBench: A Fine-Grained Multi-Task Benchmark for Evaluating Visual World Knowledge in MLLMs** | [[paper](https://neurips.cc/virtual/2026/poster/139562)] | — |
| 2026 | ICLR | **VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models** | [[paper](https://iclr.cc/virtual/2026/poster/10007560)] | — |
| 2026 | CVPR | **VL-RouterBench: A Benchmark for Vision-Language Model Routing** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_VL-RouterBench_A_Benchmark_for_Vision-Language_Model_Routing_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **VLIC: Vision-Language Models As Perceptual Judges for Human-Aligned Image Compression** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sargent_VLIC_Vision-Language_Models_As_Perceptual_Judges_for_Human-Aligned_Image_Compression_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **VLMs Trace Without Tracking: Diagnosing Failures in Visual Path Following** | [[paper](https://neurips.cc/virtual/2026/poster/150642)] | — |
| 2026 | CVPR | **VS-Bench: Evaluating VLMs for Strategic Abilities in Multi-Agent Environments** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_VS-Bench_Evaluating_VLMs_for_Strategic_Abilities_in_Multi-Agent_Environments_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **WeatherReasonSeg: A Benchmark for Weather-Aware Reasoning Segmentation in Visual Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4908)] | — |
| 2026 | EMNLP | **WebRISE: Requirement-Induced State Evaluation for MLLM-Generated Web Artifacts** | [[paper](https://aclanthology.org/2026.emnlp-main.537/)] | — |
| 2026 | NeurIPS | **When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity** | [[paper](https://neurips.cc/virtual/2026/poster/139413)] | — |
| 2026 | NeurIPS | **When Medical VLMs Stop Understanding: MedTEC-Bench for Probing Semantic Specificity** | [[paper](https://neurips.cc/virtual/2026/poster/139493)] | — |
| 2026 | EMNLP | **When No Answer Is Correct: Diagnosing Absent Answer Detection for MLLMs in Video Understanding** | [[paper](https://aclanthology.org/2026.emnlp-main.980/)] | — |
| 2026 | EMNLP | **When VLMs ’Fix’ Students: Identifying and Penalizing Over-Correction in the Evaluation of Multi-line Handwritten Math OCR** | [[paper](https://aclanthology.org/2026.emnlp-main.476/)] | — |
| 2026 | NeurIPS | **Which Way Did It Move? Diagnosing and Overcoming Directional Motion Blindness in Video LLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153430)] | — |
| 2026 | ECCV | **Why Far Looks Up: Probing Spatial Representation in Vision-Language Models** | [[paper](https://eccv.ecva.net/virtual/2026/poster/5463)] | — |
| 2026 | ICLR | **WorldSense: Evaluating Real-world Omnimodal Understanding for Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2026/poster/10008855)] | — |
| 2026 | ECCV | **X-Stream: Benchmarking MLLMs as Multiplexers for Multi-Stream Understanding** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3686)] | — |
| 2025 | ICCV | **4D-Bench: Benchmarking Multi-modal Large Language Models for 4D Object Understanding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhu_4D-Bench_Benchmarking_Multi-modal_Large_Language_Models_for_4D_Object_Understanding_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **A Structured Framework for Evaluating and Enhancing Interpretive Capabilities of Multimodal LLMs in Culturally Situated Tasks** | [[paper](https://aclanthology.org/2025.findings-emnlp.103/)] | — |
| 2025 | ACL | **A Survey of Mathematical Reasoning in the Era of Multimodal Large Language Model: Benchmark, Method & Challenges** | [[paper](https://aclanthology.org/2025.findings-acl.614/)] | — |
| 2025 | EMNLP | **AbsVis – Benchmarking How Humans and Vision-Language Models “See” Abstract Concepts in Images** | [[paper](https://aclanthology.org/2025.emnlp-main.417/)] | — |
| 2025 | ACL | **ActiView: Evaluating Active Perception Ability for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.acl-long.376/)] | — |
| 2025 | ICML | **AffectGPT: A New Dataset, Model, and Benchmark for Emotion Understanding with Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/lian25a.html)] | — |
| 2025 | ICCV | **AgroBench: Vision-Language Model Benchmark in Agriculture** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Shinoda_AgroBench_Vision-Language_Model_Benchmark_in_Agriculture_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **AlignMMBench: Evaluating Chinese Multimodal Alignment in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.acl-long.327/)] | — |
| 2025 | EMNLP | **Are Vision-Language Models Safe in the Wild? A Meme-Based Benchmark Study** | [[paper](https://aclanthology.org/2025.emnlp-main.1555/)] | — |
| 2025 | ACL | **Argus: Benchmarking and Enhancing Vision-Language Models for 3D Radiology Report Generation** | [[paper](https://aclanthology.org/2025.findings-acl.845/)] | — |
| 2025 | ACL | **Asclepius: A Spectrum Evaluation Benchmark for Medical Multi-Modal Large Language Models** | [[paper](https://aclanthology.org/2025.acl-long.1178/)] | — |
| 2025 | CVPR | **Automated Generation of Challenging Multiple-Choice Questions for Vision Language Model Evaluation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Automated_Generation_of_Challenging_Multiple-Choice_Questions_for_Vision_Language_Model_CVPR_2025_paper.html)] | — |
| 2025 | ICLR | **BALROG: Benchmarking Agentic LLM and VLM Reasoning On Games** | [[paper](https://iclr.cc/virtual/2025/poster/28856)] | — |
| 2025 | EMNLP | **BannerBench: Benchmarking Vision Language Models for Multi-Ad Selection with Human Preferences** | [[paper](https://aclanthology.org/2025.findings-emnlp.1311/)] | — |
| 2025 | ACL | **Benchmarking and Improving Large Vision-Language Models for Fundamental Visual Graph Understanding and Reasoning** | [[paper](https://aclanthology.org/2025.acl-long.1482/)] | — |
| 2025 | CVPR | **Benchmarking Large Vision-Language Models via Directed Scene Graph for Comprehensive Image Captioning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lu_Benchmarking_Large_Vision-Language_Models_via_Directed_Scene_Graph_for_Comprehensive_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Benchmarking Multimodal Large Language Models Against Image Corruptions** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Qiu_Benchmarking_Multimodal_Large_Language_Models_Against_Image_Corruptions_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Can MLLMs Reason in Multimodality? EMMA: An Enhanced MultiModal ReAsoning Benchmark** | [[paper](https://proceedings.mlr.press/v267/hao25a.html)] | — |
| 2025 | EMNLP | **Can Multimodal LLMs See Materials Clearly? A Multimodal Benchmark on Materials Characterization** | [[paper](https://aclanthology.org/2025.findings-emnlp.235/)] | — |
| 2025 | ACL | **Can Vision-Language Models Evaluate Handwritten Math?** | [[paper](https://aclanthology.org/2025.acl-long.720/)] | — |
| 2025 | EMNLP | **Can you SPLICE it together? A Human Curated Benchmark for Probing Visual Reasoning in VLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.604/)] | — |
| 2025 | ICCV | **CAPTURE: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Pothiraj_CAPTURE_Evaluating_Spatial_Reasoning_in_Vision_Language_Models_via_Occluded_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **CausalVLBench: Benchmarking Visual Causal Reasoning in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.1561/)] | — |
| 2025 | ACL | **ChartEdit: How Far Are MLLMs From Automating Chart Analysis? Evaluating MLLMs’ Capability via Chart Editing** | [[paper](https://aclanthology.org/2025.findings-acl.185/)] | — |
| 2025 | EMNLP | **CIVET: Systematic Evaluation of Understanding in VLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.239/)] | — |
| 2025 | ICCV | **Constructing Ophthalmic MLLM for Positioning-diagnosis Collaboration Through Clinical Cognitive Chain Reasoning** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Constructing_Ophthalmic_MLLM_for_Positioning-diagnosis_Collaboration_Through_Clinical_Cognitive_Chain_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **CoSpace: Benchmarking Continuous Space Perception Ability for Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_CoSpace_Benchmarking_Continuous_Space_Perception_Ability_for_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **COUNTS: Benchmarking Object Detectors and Multimodal Large Language Models under Distribution Shifts** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_COUNTS_Benchmarking_Object_Detectors_and_Multimodal_Large_Language_Models_under_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Creation-MMBench: Assessing Context-Aware Creative Intelligence in MLLMs** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Fang_Creation-MMBench_Assessing_Context-Aware_Creative_Intelligence_in_MLLMs_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Defining and Evaluating Visual Language Models’ Basic Spatial Abilities: A Perspective from Psychometrics** | [[paper](https://aclanthology.org/2025.acl-long.567/)] | — |
| 2025 | ACL | **Do Vision-Language Models Have Internal World Models? Towards an Atomic Evaluation** | [[paper](https://aclanthology.org/2025.findings-acl.1342/)] | — |
| 2025 | ICLR | **Do Vision-Language Models Represent Space and How? Evaluating Spatial Frame of Reference under Ambiguities** | [[paper](https://iclr.cc/virtual/2025/poster/30786)] | — |
| 2025 | ACL | **EffiVLM-BENCH: A Comprehensive Benchmark for Evaluating Training-Free Acceleration in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.acl-long.1242/)] | — |
| 2025 | ICML | **EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents** | [[paper](https://proceedings.mlr.press/v267/yang25f.html)] | — |
| 2025 | ACL | **EssayJudge: A Multi-Granular Benchmark for Assessing Automated Essay Scoring Capabilities of Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.329/)] | — |
| 2025 | EMNLP | **Evaluating Fairness in Large Vision-Language Models Across Diverse Demographic Attributes and Prompts** | [[paper](https://aclanthology.org/2025.findings-emnlp.1251/)] | — |
| 2025 | ACL | **Evaluating Multimodal Large Language Models on Video Captioning via Monte Carlo Tree Search** | [[paper](https://aclanthology.org/2025.acl-long.323/)] | — |
| 2025 | CVPR | **Evaluating Vision-Language Models as Evaluators in Path Planning** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Aghzal_Evaluating_Vision-Language_Models_as_Evaluators_in_Path_Planning_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **Evaluating Visual and Cultural Interpretation: The K-Viscuit Benchmark with Human-VLM Collaboration** | [[paper](https://aclanthology.org/2025.acl-long.1066/)] | — |
| 2025 | EMNLP | **Exploring and Evaluating Multimodal Knowledge Reasoning Consistency of Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.639/)] | — |
| 2025 | EMNLP | **Exploring Response Uncertainty in MLLMs: An Empirical Evaluation under Misleading Scenarios** | [[paper](https://aclanthology.org/2025.emnlp-main.916/)] | — |
| 2025 | EMNLP | **FESTA: Functionally Equivalent Sampling for Trust Assessment of Multimodal LLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.657/)] | — |
| 2025 | ICCV | **Few-Shot Image Quality Assessment via Adaptation of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Few-Shot_Image_Quality_Assessment_via_Adaptation_of_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Fine-Grained Evaluation of Large Vision-Language Models in Autonomous Driving** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Fine-Grained_Evaluation_of_Large_Vision-Language_Models_in_Autonomous_Driving_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **FOCUS: Evaluating Pre-trained Vision-Language Models on Underspecification Reasoning** | [[paper](https://aclanthology.org/2025.acl-long.1337/)] | — |
| 2025 | ICML | **From Black Boxes to Transparent Minds: Evaluating and Enhancing the Theory of Mind in Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/li25bj.html)] | — |
| 2025 | NeurIPS | **From Human Attention to Diagnosis: Semantic Patch-Level Integration of Vision-Language Models in Medical Imaging** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/be7bc8aa38696723cebe296b6122d7e3-Abstract-Conference.html)] | — |
| 2025 | ICCV | **GEOBench-VLM: Benchmarking Vision-Language Models for Geospatial Tasks** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Danish_GEOBench-VLM_Benchmarking_Vision-Language_Models_for_Geospatial_Tasks_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **GODBench: A Benchmark for Multimodal Large Language Models in Video Comment Art** | [[paper](https://aclanthology.org/2025.acl-long.583/)] | — |
| 2025 | CVPR | **HEIE: MLLM-Based Hierarchical Explainable AIGC Image Implausibility Evaluator** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_HEIE_MLLM-Based_Hierarchical_Explainable_AIGC_Image_Implausibility_Evaluator_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Information Density Principle for MLLM Benchmarks** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Information_Density_Principle_for_MLLM_Benchmarks_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **IntelliCockpitBench: A Comprehensive Benchmark to Evaluate VLMs for Intelligent Cockpit** | [[paper](https://aclanthology.org/2025.findings-acl.798/)] | — |
| 2025 | EMNLP | **iVISPAR — An Interactive Visual-Spatial Reasoning Benchmark for VLMs** | [[paper](https://aclanthology.org/2025.emnlp-main.1359/)] | — |
| 2025 | ACL | **LIME: Less Is More for MLLM Evaluation** | [[paper](https://aclanthology.org/2025.findings-acl.474/)] | — |
| 2025 | EMNLP | **Looking Beyond the Pixels: Evaluating Visual Metaphor Understanding in VLMs** | [[paper](https://aclanthology.org/2025.findings-emnlp.1257/)] | — |
| 2025 | ACL | **MCS-Bench: A Comprehensive Benchmark for Evaluating Multimodal Large Language Models in Chinese Classical Studies** | [[paper](https://aclanthology.org/2025.acl-long.515/)] | — |
| 2025 | EMNLP | **MemeReaCon: Probing Contextual Meme Understanding in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.176/)] | — |
| 2025 | ICLR | **MIA-Bench: Towards Better Instruction Following Evaluation of Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2025/poster/30836)] | — |
| 2025 | ICLR | **MMAD: A Comprehensive Benchmark for Multimodal Large Language Models in Industrial Anomaly Detection** | [[paper](https://iclr.cc/virtual/2025/poster/30120)] | — |
| 2025 | ICLR | **MMIE: Massive Multimodal Interleaved Comprehension Benchmark for Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30211)] | — |
| 2025 | ICLR | **MMIU: Multimodal Multi-image Understanding for Evaluating Large Vision-Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/29339)] | — |
| 2025 | ACL | **MMRC: A Large-Scale Benchmark for Understanding Multimodal Large Language Model in Real-World Conversation** | [[paper](https://aclanthology.org/2025.acl-long.1096/)] | — |
| 2025 | ICCV | **MMReason: An Open-Ended Multi-Modal Multi-Step Reasoning Benchmark for MLLMs Toward AGI** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yao_MMReason_An_Open-Ended_Multi-Modal_Multi-Step_Reasoning_Benchmark_for_MLLMs_Toward_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **MUCAR: Benchmarking Multilingual Cross-Modal Ambiguity Resolution for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.emnlp-main.760/)] | — |
| 2025 | ACL | **Multimodal Causal Reasoning Benchmark: Challenging Multimodal Large Language Models to Discern Causal Links Across Modalities** | [[paper](https://aclanthology.org/2025.findings-acl.288/)] | — |
| 2025 | NeurIPS | **NavBench: Probing Multimodal Large Language Models for Embodied Navigation** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8932bbe603280f51d425e2781cd6ea6e-Abstract-Conference.html)] | — |
| 2025 | ICLR | **Needle In A Video Haystack: A Scalable Synthetic Evaluator for Video MLLMs** | [[paper](https://iclr.cc/virtual/2025/poster/29224)] | — |
| 2025 | CVPR | **Omnia de EgoTempo: Benchmarking Temporal Understanding of Multi-Modal LLMs in Egocentric Videos** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Plizzari_Omnia_de_EgoTempo_Benchmarking_Temporal_Understanding_of_Multi-Modal_LLMs_in_CVPR_2025_paper.html)] | — |
| 2025 | NeurIPS | **ORIGAMISPACE: Benchmarking Multimodal LLMs in Multi-Step Spatial Reasoning with Mathematical Constraints** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d2a7441f07da2c504b280c6bb583709b-Abstract-Conference.html)] | — |
| 2025 | EMNLP | **PATIMT-Bench: A Multi-Scenario Benchmark for Position-Aware Text Image Machine Translation in Large Vision-Language Models** | [[paper](https://aclanthology.org/2025.findings-emnlp.900/)] | — |
| 2025 | ICLR | **PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding** | [[paper](https://iclr.cc/virtual/2025/poster/32088)] | — |
| 2025 | EMNLP | **Probing Logical Reasoning of MLLMs in Scientific Diagrams** | [[paper](https://aclanthology.org/2025.emnlp-main.542/)] | — |
| 2025 | ICML | **Probing Visual Language Priors in VLMs** | [[paper](https://proceedings.mlr.press/v267/luo25b.html)] | — |
| 2025 | ICCV | **ProJudge: A Multi-Modal Multi-Discipline Benchmark and Instruction-Tuning Dataset for MLLM-based Process Judges** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Ai_ProJudge_A_Multi-Modal_Multi-Discipline_Benchmark_and_Instruction-Tuning_Dataset_for_MLLM-based_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **PunchBench: Benchmarking MLLMs in Multimodal Punchline Comprehension** | [[paper](https://aclanthology.org/2025.acl-long.49/)] | — |
| 2025 | EMNLP | **PunMemeCN: A Benchmark to Explore Vision-Language Models’ Understanding of Chinese Pun Memes** | [[paper](https://aclanthology.org/2025.emnlp-main.944/)] | — |
| 2025 | ICML | **RBench: Graduate-level Multi-disciplinary Benchmarks for LLM & MLLM Complex Reasoning Evaluation** | [[paper](https://proceedings.mlr.press/v267/guo25r.html)] | — |
| 2025 | ACL | **Redundancy Principles for MLLMs Benchmarks** | [[paper](https://aclanthology.org/2025.acl-long.612/)] | — |
| 2025 | ICLR | **Sample then Identify: A General Framework for Risk Control and Assessment in Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/30685)] | — |
| 2025 | ACL | **See the World, Discover Knowledge: A Chinese Factuality Evaluation for Large Vision Language Models** | [[paper](https://aclanthology.org/2025.findings-acl.844/)] | — |
| 2025 | ICCV | **SimpleVQA: Multimodal Factuality Evaluation for Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Cheng_SimpleVQA_Multimodal_Factuality_Evaluation_for_Multimodal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **SPHERE: Unveiling Spatial Blind Spots in Vision-Language Models Through Hierarchical Evaluation** | [[paper](https://aclanthology.org/2025.acl-long.568/)] | — |
| 2025 | ICLR | **SPORTU: A Comprehensive Sports Understanding Benchmark for Multimodal Large Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/27805)] | — |
| 2025 | CVPR | **Taxonomy-Aware Evaluation of Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Snaebjarnarson_Taxonomy-Aware_Evaluation_of_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Trust but Verify: Programmatic VLM Evaluation in the Wild** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Prabhu_Trust_but_Verify_Programmatic_VLM_Evaluation_in_the_Wild_ICCV_2025_paper.html)] | — |
| 2025 | EMNLP | **Unmasking Deceptive Visuals: Benchmarking Multimodal Large Language Models on Misleading Chart Question Answering** | [[paper](https://aclanthology.org/2025.emnlp-main.695/)] | — |
| 2025 | CVPR | **UPME: An Unsupervised Peer Review Framework for Multimodal Large Language Model Evaluation** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_UPME_An_Unsupervised_Peer_Review_Framework_for_Multimodal_Large_Language_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **UrbanVideo-Bench: Benchmarking Vision-Language Models on Embodied Intelligence with Video Data in Urban Spaces** | [[paper](https://aclanthology.org/2025.acl-long.1558/)] | — |
| 2025 | EMNLP | **VEHME: A Vision-Language Model For Evaluating Handwritten Mathematics Expressions** | [[paper](https://aclanthology.org/2025.emnlp-main.1619/)] | — |
| 2025 | ACL | **VF-Eval: Evaluating Multimodal LLMs for Generating Feedback on AIGC Videos** | [[paper](https://aclanthology.org/2025.acl-long.1027/)] | — |
| 2025 | CVPR | **Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Fu_Video-MME_The_First-Ever_Comprehensive_Evaluation_Benchmark_of_Multi-modal_LLMs_in_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **VisNumBench: Evaluating Number Sense of Multimodal Large Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Weng_VisNumBench_Evaluating_Number_Sense_of_Multimodal_Large_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ICML | **Visual Graph Arena: Evaluating Visual Conceptualization of Vision and Multimodal Large Language Models** | [[paper](https://proceedings.mlr.press/v267/babaiee25a.html)] | — |
| 2025 | NeurIPS | **VLMs have Tunnel Vision: Evaluating Nonlocal Visual Reasoning in Leading VLMs** | [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/717b9fd2ede6b8a9971a296d5179df89-Abstract-Conference.html)] | — |
| 2025 | ICLR | **VOILA: Evaluation of MLLMs For Perceptual Understanding and Analogical Reasoning** | [[paper](https://iclr.cc/virtual/2025/poster/28264)] | — |
| 2025 | ACL | **WebUIBench: A Comprehensive Benchmark for Evaluating Multimodal Large Language Models in WebUI-to-Code** | [[paper](https://aclanthology.org/2025.findings-acl.815/)] | — |
| 2025 | EMNLP | **WildScore: Benchmarking MLLMs in-the-Wild Symbolic Music Reasoning** | [[paper](https://aclanthology.org/2025.emnlp-main.853/)] | — |
| 2025 | ACL | **WinSpot: GUI Grounding Benchmark with Multimodal Large Language Models** | [[paper](https://aclanthology.org/2025.acl-short.85/)] | — |
| 2025 | ICLR | **ZooProbe: A Data Engine for Evaluating, Exploring, and Evolving Large-scale Training Data for Multimodal LLMs** | [[paper](https://iclr.cc/virtual/2025/poster/29564)] | — |
| 2024 | EMNLP | *****YesBut***: A High-Quality Annotated Multimodal Dataset for evaluating Satire Comprehension capability of Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.937/)] | — |
| 2024 | ECCV | **A Comprehensive Study of Multimodal Large Language Models for Image Quality Assessment** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1112)] | — |
| 2024 | EMNLP | **ActPlan-1K: Benchmarking the Procedural Planning Ability of Visual Language Models in Household Activities** | [[paper](https://aclanthology.org/2024.emnlp-main.833/)] | — |
| 2024 | EMNLP | **African or European Swallow? Benchmarking Large Vision-Language Models for Fine-Grained Object Classification** | [[paper](https://aclanthology.org/2024.emnlp-main.154/)] | — |
| 2024 | ECCV | **AutoEval-Video: An Automatic Benchmark for Assessing Large Vision Language Models in Open-Ended Video Question Answering** | [[paper](https://eccv.ecva.net/virtual/2024/poster/1092)] | — |
| 2024 | EMNLP | **Benchmarking Vision Language Models for Cultural Understanding** | [[paper](https://aclanthology.org/2024.emnlp-main.329/)] | — |
| 2024 | EMNLP | **CELLO: Causal Evaluation of Large Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.1247/)] | — |
| 2024 | EMNLP | **ChartInsights: Evaluating Multimodal Large Language Models for Low-Level Chart Question Answering** | [[paper](https://aclanthology.org/2024.findings-emnlp.710/)] | — |
| 2024 | EMNLP | **CONSTRUCTURE: Benchmarking CONcept STRUCTUre REasoning for Multimodal Large Language Models** | [[paper](https://aclanthology.org/2024.findings-emnlp.285/)] | — |
| 2024 | EMNLP | **ERVQA: A Dataset to Benchmark the Readiness of Large Vision Language Models in Hospital Environments** | [[paper](https://aclanthology.org/2024.emnlp-main.873/)] | — |
| 2024 | EMNLP | **From Local Concepts to Universals: Evaluating the Multicultural Understanding of Vision-Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.385/)] | — |
| 2024 | ICLR | **MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts** | [[paper](https://arxiv.org/abs/2310.02255)] [[code](https://github.com/lupantech/MathVista)] | UCLA |
| 2024 | EMNLP | **MIBench: Evaluating Multimodal Large Language Models over Multiple Images** | [[paper](https://aclanthology.org/2024.emnlp-main.1250/)] | — |
| 2024 | ICML | **MM-Vet: Evaluating Large Multimodal Models for Integrated Capabilities** | [[paper](https://arxiv.org/abs/2308.02490)] [[code](https://github.com/yuweihao/MM-Vet)] | University of California, Los Angeles |
| 2024 | EMNLP | **MMCode: Benchmarking Multimodal Large Language Models for Code Generation with Visually Rich Programming Problems** | [[paper](https://aclanthology.org/2024.findings-emnlp.42/)] | — |
| 2024 | CVPR | **MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI** | [[paper](https://arxiv.org/abs/2311.16502)] [[code](https://github.com/MMMU-Benchmark/MMMU)] | University of Hong Kong |
| 2024 | CVPR | **SEED-Bench: Benchmarking Multimodal LLMs With Generative Comprehension** | [[paper](https://arxiv.org/abs/2307.16125)] [[code](https://github.com/AILab-CVC/SEED-Bench)] | Tencent AI Lab |
| 2023 | ICLR | **Winoground: Probing Vision and Language Models for Visio-Linguistic Compositionality** | [[paper](https://arxiv.org/abs/2204.03162)] | AI2 |

### Domain-Specific VLMs and Applications
_(53 papers)_
| Year | Pub | Title | Links | Main Institution |
|:---:|:---:|:---|:---:|:---:|
| 2026 | ACL | **A Survey on MLLM-based Visually Rich Document Understanding: Methods, Challenges, and Emerging Trends** | [[paper](https://aclanthology.org/2026.findings-acl.652/)] | — |
| 2026 | EMNLP | **Aligned but Not Partner-Specific: How Multimodal LLM Agents Succeed in Reference Games Without Forming Conceptual Pacts** | [[paper](https://aclanthology.org/2026.emnlp-main.1978/)] | — |
| 2026 | ACL | **Attention as Selector: Unlocking VLM Attention for Long Document Page Retrieval** | [[paper](https://aclanthology.org/2026.acl-long.1117/)] | — |
| 2026 | EMNLP | **BreastGPT: A Multimodal Large Language Model for the Full Spectrum of Breast Cancer Clinical Routine** | [[paper](https://aclanthology.org/2026.emnlp-main.740/)] | — |
| 2026 | EMNLP | **Can MLLMs Perceive and Describe Medical Image Quality Beyond Scores?** | [[paper](https://aclanthology.org/2026.emnlp-main.1129/)] | — |
| 2026 | ICLR | **CerebraGloss: Instruction-Tuning a Large Vision-Language Model for Fine-Grained Clinical EEG Interpretation** | [[paper](https://iclr.cc/virtual/2026/poster/10008945)] | — |
| 2026 | NeurIPS | **CRAFT: Causal Responsibility and Failure Tracing in Medical Vision Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/149960)] | — |
| 2026 | ECCV | **Discrete Diffusion Models with MLLMs for Unified Medical Multimodal Generation** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3279)] | — |
| 2026 | NeurIPS | **EasyLens: A Training-Free Plug-and-Play Subtle-Lesion Representation Amplifier for Medical Vision-Language Models** | [[paper](https://neurips.cc/virtual/2026/poster/151511)] [[code](https://github.com/wanghao1118/EasyLens)] | — |
| 2026 | NeurIPS | **From Perception to Punchline: Empowering VLM with the Art of In-the-wild Memes** | [[paper](https://neurips.cc/virtual/2026/poster/153962)] | — |
| 2026 | CVPR | **Medic-AD: Towards Medical Vision-Language Model's Clinical Intelligence** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Park_Medic-AD_Towards_Medical_Vision-Language_Models_Clinical_Intelligence_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **Mitigating Manifold Departure: Uncertainty-Aware Subspace Rectification for Trustworthy MLLM Decoding** | [[paper](https://proceedings.mlr.press/v306/zhuang26c.html)] | — |
| 2026 | CVPR | **Mostly Text, Smart Visuals: Asymmetric Text-Visual Pruning for Large Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Mostly_Text_Smart_Visuals_Asymmetric_Text-Visual_Pruning_for_Large_Vision-Language_CVPR_2026_paper.html)] | — |
| 2026 | NeurIPS | **Multimodal LLMs Outperform Pathology Foundation Models in Cross-Domain Histological Similarity** | [[paper](https://neurips.cc/virtual/2026/poster/152201)] | — |
| 2026 | NeurIPS | **PathView-Bench: Can Multimodal Large Language Models Achieve Fine-grained Multiscale Understanding of Pathology Images?** | [[paper](https://neurips.cc/virtual/2026/poster/139172)] | — |
| 2026 | CVPR | **RNED: Rotary Number Encoding and Decoding for Medical VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_RNED_Rotary_Number_Encoding_and_Decoding_for_Medical_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ECCV | **RSICCLLM: A Multimodal Large Language Model for Remote Sensing Image Change Captioning** | [[paper](https://eccv.ecva.net/virtual/2026/poster/3916)] | — |
| 2026 | CVPR | **See and Fix the Flaws: Enabling VLMs and Diffusion Models to Comprehend Visual Artifacts via Agentic Data Synthesis** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Park_See_and_Fix_the_Flaws_Enabling_VLMs_and_Diffusion_Models_CVPR_2026_paper.html)] | — |
| 2026 | EMNLP | **Solve the Missing First Step: Can VLMs Standardize Raw Heterogeneous Medical Data?** | [[paper](https://aclanthology.org/2026.emnlp-main.1001/)] | — |
| 2026 | CVPR | **SPARK: Sim-ready Part-level Articulated Reconstruction with VLM Knowledge** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/He_SPARK_Sim-ready_Part-level_Articulated_Reconstruction_with_VLM_Knowledge_CVPR_2026_paper.html)] | — |
| 2026 | CVPR | **Sparse Spectral LoRA: Routed Experts for Medical VLMs** | [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Nejatimanzari_Sparse_Spectral_LoRA_Routed_Experts_for_Medical_VLMs_CVPR_2026_paper.html)] | — |
| 2026 | ICML | **SPLIT-VLM: Salience-Guided Partitioning towards Local Coverage for Importance-Aware Token Dropping in Vision-Language Models** | [[paper](https://proceedings.mlr.press/v306/lee26ap.html)] | — |
| 2026 | EMNLP | **State-Conditioned Visual Evidence Retrieval for Fine-Grained Perception in Document Vision-Language Models** | [[paper](https://aclanthology.org/2026.emnlp-main.868/)] | — |
| 2026 | NeurIPS | **TACT-KV: Tri-Axis Cosine Transform for Compressing Volumetric KV Caches in Medical VLMs** | [[paper](https://neurips.cc/virtual/2026/poster/153041)] | — |
| 2026 | ECCV | **Towards Reliable Medical Large Vision-Language Models via Counterfactual Preference Optimization** | [[paper](https://eccv.ecva.net/virtual/2026/poster/4374)] | — |
| 2026 | EMNLP | **Unmasking Superficial Honesty: Mechanistic Head-Driven Activation Steering for Sycophancy-Free Medical VLMs** | [[paper](https://aclanthology.org/2026.emnlp-main.1732/)] | — |
| 2026 | NeurIPS | **Urgency-Aware Autoregressive VLMs for Unanticipated Healthcare Occurrences** | [[paper](https://neurips.cc/virtual/2026/poster/149641)] | — |
| 2026 | ICLR | **VLMgineer: Vision-Language Models as Robotic Toolsmiths** | [[paper](https://iclr.cc/virtual/2026/poster/10007495)] | — |
| 2025 | ICCV | **Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data and Metric Perspectives** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Xie_Are_VLMs_Ready_for_Autonomous_Driving_An_Empirical_Study_from_ICCV_2025_paper.html)] | — |
| 2025 | ICLR | **Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model** | [[paper](https://iclr.cc/virtual/2025/poster/28149)] | — |
| 2025 | CVPR | **BIOMEDICA: An Open Biomedical Image-Caption Archive, Dataset, and Vision-Language Models Derived from Scientific Literature** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Lozano_BIOMEDICA_An_Open_Biomedical_Image-Caption_Archive_Dataset_and_Vision-Language_Models_CVPR_2025_paper.html)] | — |
| 2025 | ACL | **ChartCoder: Advancing Multimodal Large Language Model for Chart-to-Code Generation** | [[paper](https://aclanthology.org/2025.acl-long.363/)] | — |
| 2025 | ICCV | **Effective Training Data Synthesis for Improving MLLM Chart Understanding** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_Effective_Training_Data_Synthesis_for_Improving_MLLM_Chart_Understanding_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Exploring Compositional Generalization of Multimodal LLMs for Medical Imaging** | [[paper](https://aclanthology.org/2025.acl-long.639/)] | — |
| 2025 | ACL | **Improving Medical Large Vision-Language Models with Abnormal-Aware Feedback** | [[paper](https://aclanthology.org/2025.acl-long.636/)] | — |
| 2025 | ICLR | **Interpretable Bilingual Multimodal Large Language Model for Diverse Biomedical Tasks** | [[paper](https://iclr.cc/virtual/2025/poster/32076)] | — |
| 2025 | EMNLP | **MediVLM: A Vision Language Model for Radiology Report Generation from Medical Images** | [[paper](https://aclanthology.org/2025.findings-emnlp.544/)] | — |
| 2025 | ICLR | **MMed-RAG: Versatile Multimodal RAG System for Medical Vision Language Models** | [[paper](https://iclr.cc/virtual/2025/poster/28145)] | — |
| 2025 | ICML | **MMedPO: Aligning Medical Vision-Language Models with Clinical-Aware Multimodal Preference Optimization** | [[paper](https://proceedings.mlr.press/v267/zhu25v.html)] | — |
| 2025 | EMNLP | **On the Perception Bottleneck of VLMs for Chart Understanding** | [[paper](https://aclanthology.org/2025.findings-emnlp.573/)] | — |
| 2025 | CVPR | **PhysVLM: Enabling Visual Language Models to Understand Robotic Physical Reachability** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_PhysVLM_Enabling_Visual_Language_Models_to_Understand_Robotic_Physical_Reachability_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **SkySense-O: Towards Open-World Remote Sensing Interpretation with Vision-Centric Visual-Language Modeling** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_SkySense-O_Towards_Open-World_Remote_Sensing_Interpretation_with_Vision-Centric_Visual-Language_Modeling_CVPR_2025_paper.html)] | — |
| 2025 | CVPR | **SlideChat: A Large Vision-Language Assistant for Whole-Slide Pathology Image Understanding** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_SlideChat_A_Large_Vision-Language_Assistant_for_Whole-Slide_Pathology_Image_Understanding_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **SmolDocling: An ultra-compact vision-language model for end-to-end multi-modal document conversion** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Nassar_SmolDocling_An_ultra-compact_vision-language_model_for_end-to-end_multi-modal_document_conversion_ICCV_2025_paper.html)] | — |
| 2025 | ICCV | **Uncertainty-Driven Expert Control: Enhancing the Reliability of Medical Vision-Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Liang_Uncertainty-Driven_Expert_Control_Enhancing_the_Reliability_of_Medical_Vision-Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | CVPR | **VILA-M3: Enhancing Vision-Language Models with Medical Expert Knowledge** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Nath_VILA-M3_Enhancing_Vision-Language_Models_with_Medical_Expert_Knowledge_CVPR_2025_paper.html)] | — |
| 2025 | ICCV | **Web Artifact Attacks Disrupt Vision Language Models** | [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Qraitem_Web_Artifact_Attacks_Disrupt_Vision_Language_Models_ICCV_2025_paper.html)] | — |
| 2025 | ACL | **Why Vision Language Models Struggle with Visual Arithmetic? Towards Enhanced Chart and Geometry Understanding** | [[paper](https://aclanthology.org/2025.findings-acl.249/)] | — |
| 2025 | CVPR | **XLRS-Bench: Could Your Multimodal LLMs Understand Extremely Large Ultra-High-Resolution Remote Sensing Imagery?** | [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_XLRS-Bench_Could_Your_Multimodal_LLMs_Understand_Extremely_Large_Ultra-High-Resolution_Remote_CVPR_2025_paper.html)] | — |
| 2024 | EMNLP | **Is GPT-4V (ision) All You Need for Automating Academic Data Visualization? Exploring Vision-Language Models’ Capability in Reproducing Academic Charts** | [[paper](https://aclanthology.org/2024.findings-emnlp.485/)] | — |
| 2024 | EMNLP | **MACAROON: Training Vision-Language Models To Be Your Engaged Partners** | [[paper](https://aclanthology.org/2024.findings-emnlp.454/)] | — |
| 2024 | EMNLP | **RULE: Reliable Multimodal RAG for Factuality in Medical Vision Language Models** | [[paper](https://aclanthology.org/2024.emnlp-main.62/)] | — |
| 2024 | EMNLP | **Towards Injecting Medical Visual Knowledge into Multimodal LLMs at Scale** | [[paper](https://aclanthology.org/2024.emnlp-main.418/)] | — |
<!-- PAPER_TABLES:END -->

## Contributing

Welcome to contribute! Please open a Pull Request or Issue for a missing
peer-reviewed VLM paper or an incorrect entry.

1. Follow the exact format of the existing table entries.
2. Include the original publication venue and year; this list targets major conferences.
3. Ensure the `[paper]` link works. Add a `[code]` link when an official implementation is available.
4. Keep entries within the most specific applicable section and avoid duplicates.

## License

Released under the [MIT License](LICENSE).