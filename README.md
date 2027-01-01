![Banner](./assets/banner.png)

<div align="center">

# 👋 Wisit Srimala

**Tinkerer · Self-hoster · Local-AI enthusiast**

I run a small AI lab on the desk next to me, quantize open models in my spare time, and print the parts I need on a 3D printer I can't stop upgrading. Based in Bangkok, Thailand 🇹🇭

🔭 **Currently:** quantizing Qwen4-35B-A3B · serving DeepSeek V4.1 Flash 1017, GLM 5.3 Flash & Inkling 2 Small (lineup rotates per task)

[![GitHub followers](https://img.shields.io/github/followers/palmfuture?style=for-the-badge&logo=github&label=GitHub)](https://github.com/palmfuture)
[![Hugging Face](https://img.shields.io/badge/-HuggingFace-F5C518?style=for-the-badge&logo=huggingface&labelColor=1b1b1b)](https://huggingface.co/palmfuture)

</div>

---

## 🧠 What I'm into

- **Running LLMs locally** — I operate a 2× DGX Spark build plus a 4× RTX 3060 cluster, serving a task-dependent lineup — DeepSeek V4.1 Flash 1017, GLM 5.3 Flash, Inkling 2 Small — and I care about squeezing maximum tokens/sec per watt.
- **Quantization & model packaging** — I take open weights and repackage them into GPTQ / FP8 / NVFP4 formats that actually run well on consumer & edge hardware.
- **Self-hosting & infrastructure** — Docker, Nginx, Go services, and glue code that makes small clusters behave.
- **3D printing** — Bambu Lab A1, PETG preferred, currently printing parts for my own hardware projects.
- **Building small, boring, reliable tools** — CLIs and utilities that do one thing well (and I use daily).

## 🤗 Hugging Face — my main contribution

I publish quantized models to **Hugging Face** — collectively **~2M downloads** and counting.

| Model | Format | Downloads | Likes |
|-------|--------|----------:|------:|
| [Qwen3.6-35B-A3B-GPTQ-Int4](https://huggingface.co/palmfuture/Qwen3.6-35B-A3B-GPTQ-Int4) | GPTQ-Int4 | **1,918,458** | **33** |
| [Qwen3.6-27B-GPTQ-Int4](https://huggingface.co/palmfuture/Qwen3.6-27B-GPTQ-Int4) | GPTQ-Int4 | 59,709 | 2 |
| [Qwen3.8-27B-GPTQ-Int4](https://huggingface.co/palmfuture/Qwen3.8-27B-GPTQ-Int4) | GPTQ-Int4 | 22,842 | 7 |
| [Ornith-1.0-35B-NVFP4A16](https://huggingface.co/palmfuture/Ornith-1.0-35B-NVFP4A16) | NVFP4-A16 | 8,912 | 2 |
| [Nex-N2-mini-NVFP4A16](https://huggingface.co/palmfuture/Nex-N2-mini-NVFP4A16) | NVFP4-A16 | 3,367 | 0 |
| [gemma-4-12B-it-INT4-W4A16](https://huggingface.co/palmfuture/gemma-4-12B-it-INT4-W4A16) | INT4-W4A16 | 1,596 | 0 |
| [gemma-4-12B-it-FP8](https://huggingface.co/palmfuture/gemma-4-12B-it-FP8) | FP8 | 954 | 1 |
| [Nex-N2-mini-GPTQ-Int4](https://huggingface.co/palmfuture/Nex-N2-mini-GPTQ-Int4) | GPTQ-Int4 | 838 | 0 |
| [Qwen4-35B-A3B-GPTQ-Int4](https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4) | GPTQ-Int4 | 3,420 | 7 |
| [Qwen-AgentWorld-35B-A3B-NVFP4A16](https://huggingface.co/palmfuture/Qwen-AgentWorld-35B-A3B-NVFP4A16) | NVFP4-A16 | 497 | 0 |
| [gemma-4-12B-it-NVFP4A16](https://huggingface.co/palmfuture/gemma-4-12B-it-NVFP4A16) | NVFP4-A16 | 327 | 0 |
| [Qwen3.8-27B-pi-GPTQ-Int4](https://huggingface.co/palmfuture/Qwen3.8-27B-pi-GPTQ-Int4) | GPTQ-Int4 | 282 | 2 |
| [DaisyRose-27B-GPTQ-Int4](https://huggingface.co/palmfuture/DaisyRose-27B-GPTQ-Int4) | GPTQ-Int4 | 79 | 0 |
| [Qwen4-35B-A3B-EXL3-4.0bpw](https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw) | EXL3-4.0bpw | 96 | 1 |
| [Qwen4-35B-A3B-EXL3-3.5bpw](https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw) | EXL3-3.5bpw | 62 | 0 |
| [paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw](https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw) | S4X-RPQ-2.5bpw | 17 | 1 |
| [paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw](https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw) | S4X-RPQ-3.0bpw | 19 | 1 |
| [paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw](https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw) | S4X-RPQ-3.5bpw | 22 | 1 |
| [paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw](https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw) | S4X-RPQ-4.0bpw | 34 | 1 |

*All-time downloads & likes, refreshed Dec 2026 via the HF API.*

👉 **Full list:** [huggingface.co/palmfuture](https://huggingface.co/palmfuture)

## 🖥️ The lab

| Node | Hardware | What runs there |
|------|----------|-----------------|
| spark · spark2 | 2× NVIDIA DGX Spark (GB10) | Large models & LLM experiments — model lineup rotates per task |
| cluster | 4× RTX 3060, Ubuntu | Small-to-medium models, batch jobs |
| Bambu Lab A1 | 3D printer, PETG | Enclosures & parts for the rack |

## 🔧 Interesting projects

- **[Qwen4-35B-A3B-GPTQ-Int4](https://github.com/palmfuture/Qwen4-35B-A3B-GPTQ-Int4)** ★1 — Scripts, patches & benchmarks for serving the GPTQ-Int4 build on 4× RTX 3060 12 GB: 500k-token context, 8 concurrent requests, vision + MTP speculative decoding. Python.
- **[vllm-default-thinking-budget](https://github.com/palmfuture/vllm-default-thinking-budget)** ★3 — Injects a default `thinking_token_budget` and `presence_penalty` into vLLM, fixing the gap where models lose reasoning behavior by default. Shell.
- **[qwen3.8-27b-sglang-gptq](https://github.com/palmfuture/qwen3.8-27b-sglang-gptq)** ★0 — Serves Qwen3.8-27B-GPTQ-Int4 on SGLang with working MTP speculative decoding (GPTQ/Marlin MTP-head fix). Python.
- **[dsh-ssh-plugin](https://github.com/palmfuture/dsh-ssh-plugin)** ★0 — SSH remote-control plugin for DeepSeek Harness: run commands, copy files, and drive interactive shells on other machines over OpenSSH. JavaScript.
- More experiments, notes, and one-off utilities land here when they're worth keeping.

## 🛠️ Tech I work with

![Go](https://img.shields.io/badge/-Go-00ADD8?style=flat&logo=go&logoColor=white)
![JavaScript](https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/-TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/-React-61DAFB?style=flat&logo=react&logoColor=black)
![Node.js](https://img.shields.io/badge/-Node.js-339933?style=flat&logo=node.js&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white)
![Arduino](https://img.shields.io/badge/-Arduino-00979D?style=flat&logo=arduino&logoColor=white)

## 📊 GitHub stats

<div align="center">

<img src="./assets/stats.svg" alt="GitHub stats" />
<img src="./assets/langs.svg" alt="Top languages" />

</div>

---

<div align="center">

*Home lab: powered by ❤️ and a fully-loaded PSU*
<br/>
📫 Reach me: [GitHub](https://github.com/palmfuture) · [Hugging Face](https://huggingface.co/palmfuture)

</div>