<img src="assets/myom-banner.webp" alt="MYOM Make Your Own AI Model">

<p align="center"><img src="assets/myom-logo.webp" width="160" alt="MYOM logo"></p>

# MYOM: Make Your Own AI Model, LLM Easy Training on Your Own PC

**Your PC. Your books. Your AI model.** Paste a model link or point to a folder on your computer, teach it from your books, dissertations, PDFs, and web pages, and compile it into a model that is truly yours. No giant GPU required. Slow is allowed. Honest time simulation first, so you know before you start.

<p align="center">
<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom"><img src="https://img.shields.io/badge/STAR_THIS_REPO-FFD700?style=for-the-badge&logo=github&logoColor=black" alt="Star"></a>
<a href="https://github.com/richkeyricks"><img src="https://img.shields.io/badge/FOLLOW_RichKeyRick-00C2FF?style=for-the-badge&logo=github&logoColor=black" alt="Follow"></a>
<a href="https://richkeyrick.com"><img src="https://img.shields.io/badge/RICHKEYRICK.COM-111111?style=for-the-badge" alt="Website"></a>
<a href="https://www.youtube.com/@richkeyrick"><img src="https://img.shields.io/badge/YouTube_@richkeyrick-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>
<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom/releases"><img src="https://img.shields.io/badge/NEW_RELEASE-v0.1.0-FF6B00?style=for-the-badge&logo=rocket&logoColor=white" alt="Release"></a>
<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom/discussions"><img src="https://img.shields.io/badge/JOIN_DISCUSSIONS-7C3AED?style=for-the-badge" alt="Discussions"></a>
<a href="guides/quick-start.md"><img src="https://img.shields.io/badge/QUICK_START-059669?style=for-the-badge" alt="Quick start"></a>
<a href="simulator/myom_simulator.py"><img src="https://img.shields.io/badge/RUN_SIMULATOR-2563EB?style=for-the-badge" alt="Simulator"></a>
</p>

<p align="center">
<img src="https://img.shields.io/badge/AI-111827?style=flat-square" alt="AI">
<img src="https://img.shields.io/badge/LLM-7C3AED?style=flat-square" alt="LLM">
<img src="https://img.shields.io/badge/Python_3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/LoRA_QLoRA-E11D48?style=flat-square" alt="LoRA">
<img src="https://img.shields.io/badge/RAG_cited-0EA5E9?style=flat-square" alt="RAG">
<img src="https://img.shields.io/badge/CPU_first-16A34A?style=flat-square" alt="CPU first">
<img src="https://img.shields.io/badge/Teknologi_Viral-ecosystem-0284C7?style=flat-square" alt="Teknologi Viral">
<img src="https://img.shields.io/badge/RichKeyRick-original_work-FFD700?style=flat-square" alt="RichKeyRick">
<img src="https://img.shields.io/badge/Clean_code-no_secrets_no_tracking-065F46?style=flat-square" alt="Clean">
<img src="https://img.shields.io/github/stars/richkeyricks/ai-llm-easy-training-myom?style=social" alt="Stars">
<img src="https://img.shields.io/github/forks/richkeyricks/ai-llm-easy-training-myom?style=social" alt="Forks">
<img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT">
</p>

<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom"><img src="assets/star-this-repo.webp" alt="Star this repo"></a>

## Your model took years of knowledge to imagine. Owning it takes one star.

This research took a very long time: comparing training methods, memory math, licenses, and real hardware limits, so an ordinary person with an ordinary PC is not sold a fantasy. If MYOM helps you build your own model, **please be generous: follow RichKeyRick and give this repository a star**.

## Run the app in one minute

```bash
git clone https://github.com/richkeyricks/ai-llm-easy-training-myom
cd ai-llm-easy-training-myom
python3 app.py
# open http://127.0.0.1:8765
```

Teach it from your books, dissertations, PDFs, and articles. Ask it and get cited answers. Build the LoRA dataset and Ollama Modelfile with one click, then train a small open model with `train_lora.py` or run it in Ollama today. The simulator is one feature inside the app, not the app itself.

## Light and stable start: 4 to 8 GB RAM

| Your RAM | Start model | Q4 size | Path |
|---|---|---|---|
| 4 GB | 0.8B small model | about 0.6 GB | RAG cited answers on CPU, stable |
| 8 GB | 1.5B to 3B small model | about 1.1 to 2 GB | RAG plus LoRA dataset, train in stages |
| 16 GB | 3B to 8B | about 2 to 5 GB | RAG plus LoRA with modest GPU |

MYOM defaults to the light path. No giant download, no crash, teach today on an ordinary laptop.

## The honest physics

Training a 7B model from scratch on a high-end GPU takes years. Personalizing a small open model takes hours to weeks, and that is the real door. Facts go into cited RAG, because fine-tuning facts raises hallucination. Style and specialization go into LoRA.

$$Memory_{QLoRA} \approx \frac{Parameters \times 4\ bits}{8} + Adapter + Activations$$

$$Time = \frac{Tokens \times Epochs}{Throughput\ tokens/second}$$

```mermaid
flowchart LR
  A[Model link or folder] --> B{License and format check}
  B --> C[Books PDFs web]
  C --> D[RAG with citations]
  C --> E[LoRA QLoRA style]
  D --> F[Your model]
  E --> F
  F --> G[Export GGUF for Ollama]
  H[Hardware simulator] --> B
```

## Technology matrix

| Layer | Choice | Why |
|---|---|---|
| Simulator | Python 3 standard library | Runs anywhere, honest verdict |
| Facts | RAG with citations | No hallucinated memory |
| Style | LoRA and QLoRA | Small VRAM, real personalization |
| Export | GGUF for Ollama | Offline, yours |
| Models | Apache and MIT small models | Clean licenses |

## Frequently asked questions

**Can my ordinary PC really do this?**
Yes, in stages. RAG works today on CPU. LoRA needs modest VRAM or patience. The simulator tells you the truth before you commit.

**Can I teach it from my books and PDFs?**
Yes. Facts enter cited RAG, style enters LoRA. Check the license of every book and model.

## Ecosystem and source

Built by **T. Ricky Husny (RichKeyRick)**, https://richkeyrick.com, part of the RichKeyRick ecosystem alongside Teknologi Viral. Original work, MIT license, keep attribution and link back when you reuse it.

<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom"><img src="assets/star-months-of-nights.webp" alt="Months of sleepless nights"></a>

## Months of sleepless nights. One star makes it worth it.

<p align="center">
<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom"><img src="https://img.shields.io/badge/STAR_THIS_REPO-FFD700?style=for-the-badge&logo=github&logoColor=black" alt="Star"></a>
<a href="https://github.com/richkeyricks"><img src="https://img.shields.io/badge/FOLLOW_RichKeyRick-00C2FF?style=for-the-badge&logo=github&logoColor=black" alt="Follow"></a>
</p>
