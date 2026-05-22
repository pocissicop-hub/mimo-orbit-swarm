# MiMo Orbit Swarm

**MiMo Orbit Swarm** is a prototype AI-agent orchestration lab for testing Xiaomi MiMo models in practical builder workflows.

It simulates a small team of specialized agents:

- **Planner Agent** — decomposes tasks into milestones
- **Coder Agent** — proposes implementation steps and code patches
- **Debugger Agent** — analyzes failures and logs
- **DevOps Agent** — estimates VPS requirements and deployment risks
- **Reviewer Agent** — scores output quality, safety, and completeness

The project is designed for the **Xiaomi MiMo Orbit: 100T Token Grant for Builders** as a public proof-of-work repository.

## Why This Project

Modern builders need AI systems that can do more than answer one prompt. They need model-backed workflows that can inspect repositories, plan deployments, debug issues, and coordinate long-running tasks. This project provides a lightweight framework to evaluate Xiaomi MiMo models in that setting.

## Features

- OpenAI-compatible API client wrapper
- Multi-agent task simulation
- JSONL benchmark output
- Static dashboard for presenting results
- Prompt templates for repo inspection, debugging, and DevOps planning
- CI syntax checks

## Quick Start

```bash
git clone https://github.com/pocissicop-hub/mimo-orbit-swarm.git
cd mimo-orbit-swarm
python -m src.orbit_swarm.run_demo --task "Inspect zcash/lightwalletd and estimate VPS requirements"
```

Optional live MiMo API test:

```bash
export MIMO_API_KEY="your_key"
export MIMO_BASE_URL="https://platform.xiaomimimo.com/v1"
export MIMO_MODEL="mimo-v2.5"
python -m src.orbit_swarm.live_client --prompt "Create a deployment checklist for lightwalletd"
```

## Dashboard

Open:

```text
dashboard/index.html
```

It contains a visual project overview suitable for screenshots/proof upload.

## Grant Application Summary

Application email: `pocissicop@gmail.com`

Requested use: evaluate MiMo models on real autonomous agent workloads including repository inspection, debugging, DevOps planning, and multi-agent orchestration.

## Repository Structure

```text
src/orbit_swarm/       Python prototype
examples/              Prompt examples
docs/                  Architecture and grant proof
dashboard/             Static visual dashboard
.github/workflows/     CI checks
```

## Status

Prototype / grant application proof-of-work.
