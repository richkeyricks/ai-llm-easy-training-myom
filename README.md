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

## Install tutorials for beginners

- Windows installer and portable, step by step in Indonesian: [guides/install-windows-awam.md](guides/install-windows-awam.md)
- CLI one line with uvx, localhost in your browser: [guides/install-cli-awam.md](guides/install-cli-awam.md)

MYOM is the project. Richkeyrick AI LLM is the bundled model, fine tuned and rebuilt from clean license open weights with honest attribution. Richkeyrick AI Studio is the player and fine tuning studio, CPU and small RAM first, GPU lifts the ceiling.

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


## CPU first, GPU optional: the whole point

MYOM is not built for people who already own a big GPU. It is built for the ordinary laptop: **CPU first, small RAM first, stable first**. RAM 4 GB starts with Qwen3-0.6B Q4 at about 523 MB. RAM 8 GB starts with Qwen3-4B Q4 at about 2.5 GB. If your PC has a GPU, MYOM lifts the ceiling: bigger models, QLoRA tuning, faster training. If it does not, you still teach, ask, test, and export today.

```mermaid
flowchart TB
  subgraph PC["Your PC, CPU first"]
    RAM["RAM 4-8 GB"] --> PRESET["Preset lock: model, context, threads"]
    CPU["CPU inference GGUF"] --> PLAYER["Custom Player: test chat now"]
    GPU["GPU optional"] -. lifts ceiling .-> BIG["Bigger model + QLoRA tuning"]
  end
  BOOK["Books PDFs web dissertation"] --> TEACH["Teach: parse chunk embed index"]
  TEACH --> RAG["RAG cited answers"]
  RAG --> PLAYER
  TEACH --> DATA["LoRA dataset"]
  DATA --> TUNE["Tuning pause resume checkpoint"]
  TUNE --> EXPORT["Export GGUF + Ollama Modelfile"]
  SIM["Simulator verdict green yellow red"] --> PRESET
  SIM --> TUNE
  PLAYER --> TEST["Before after test score"]
  EXPORT --> TEST
```

```mermaid
sequenceDiagram
  participant U as User
  participant S as Simulator
  participant P as Player
  participant T as Teach RAG
  participant L as LoRA Tuning
  U->>S: RAM VRAM model tokens
  S-->>U: verdict + honest time
  U->>P: test bundled small model
  U->>T: upload book PDF
  T-->>P: cited knowledge
  U->>L: tune style specialization
  L-->>U: checkpoint pause resume
  L-->>P: exported GGUF model
```

## The physics and the math, honestly

A model is not magic. It is weights, memory bandwidth, and arithmetic.

$$Weights_{Q4} \approx Parameters \times 0.5\ bytes$$

$$KV_{cache} = 2 \times Layers \times KVheads \times Headdim \times Context \times Bytes$$

$$RAM_{needed} = Weights + KV_{cache} + Runtime + Safety\ margin$$

$$Tokens/sec \approx \frac{Memory\ bandwidth}{Bytes\ read\ per\ token}$$

$$Training\ time = \frac{Tokens \times Epochs}{Throughput}$$

$$LoRA:\ W' = W + \frac{\alpha}{r} BA,\quad r \ll d$$

That is why context is locked small on RAM 4 GB, why Q4_K_M is the default, why facts live in cited RAG instead of forced memorization, and why tuning trains a small adapter instead of the whole giant model. Physics first, marketing second.

## Feature comparison

| Feature | MYOM | AnythingLLM | LM Studio |
|---|---|---|---|
| Custom player, test model in app | Yes | Chat workspace | Yes |
| Teach from books PDF web, cited | Yes | Yes | Limited |
| Hardware simulator verdict before download | Yes | No | No |
| LoRA QLoRA tuning pause resume | Yes | No | No |
| Export your taught model GGUF Ollama | Yes | No | Run only |
| CPU small RAM preset 4-8 GB | Yes | Partial | Partial |
| Indonesian beginner wizard | Yes | No | No |
| Bigger model when GPU exists | Yes | Yes | Yes |

## Tuning: yes, and here is the honest boundary

Tuning exists in `train_lora.py` and the app builds the dataset in one click. CPU tuning is realistic only for very small models and curated data, hours, pause and resume from checkpoint. QLoRA becomes comfortable with a small GPU. MYOM says this before you start, in the simulator, not after your laptop freezes.

## Repository map

```text
app.py                 Custom player + teach + ask + build + simulator UI
myom_app/rag.py        Cited knowledge engine
myom_app/dataset.py    LoRA dataset + Ollama Modelfile builder
simulator/             Hardware verdict and honest time
train_lora.py          Real LoRA fine-tuning, checkpoint resume
docs/ guides/ data/    Architecture, quick start, model catalog
assets/                Banner, logo, star appeal images
```

## Ecosystem and source

Built by **T. Ricky Husny (RichKeyRick)**, https://richkeyrick.com, part of the RichKeyRick ecosystem alongside Teknologi Viral. Original work, MIT license, keep attribution and link back when you reuse it.

<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom"><img src="assets/star-months-of-nights.webp" alt="Months of sleepless nights"></a>

## Months of sleepless nights. One star makes it worth it.

<p align="center">
<a href="https://github.com/richkeyricks/ai-llm-easy-training-myom"><img src="https://img.shields.io/badge/STAR_THIS_REPO-FFD700?style=for-the-badge&logo=github&logoColor=black" alt="Star"></a>
<a href="https://github.com/richkeyricks"><img src="https://img.shields.io/badge/FOLLOW_RichKeyRick-00C2FF?style=for-the-badge&logo=github&logoColor=black" alt="Follow"></a>
</p>

Copyright T. Ricky Husny (RichKeyRick).
