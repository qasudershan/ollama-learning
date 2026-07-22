# Ollama on macOS — Essential Commands Reference

*By Sudershan Singh · Version 1.0 · 22 July 2026*

Install • Pull • Run • Manage • Compare local LLMs

As part of my shift from traditional QA into AI/LLM Test Automation, I've been setting up a local LLM environment using Ollama — running models like Llama 3 directly on my machine, with no API keys and no cloud dependency. Here's the reference doc I put together along the way.

---

## 1. Install Ollama

**GUI method (recommended for Mac):** Download the `.dmg` from [ollama.ai](https://ollama.ai), drag Ollama into Applications, launch it once.

**Command-line method:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```
> `-f` = fail silently on server error, `-s` = silent (no progress bar), `-S` = still show errors, `-L` = follow redirects. The script is piped straight into `sh` and executed immediately.

Verify install:
```bash
ollama --version
```

Start Ollama if not already running:
```bash
open -a Ollama
```

## 2. Pull (Download) a Model

```bash
ollama pull llama3
ollama pull llama3.2
ollama pull mistral
ollama pull codellama
ollama pull nomic-embed-text
```

List all downloaded models:
```bash
ollama list
```

## 3. Where Models Are Stored

```
~/.ollama/models/
├── manifests/registry.ollama.ai/library/<model>/<tag>   (small JSON descriptor)
└── blobs/sha256-<hash>                                   (actual weight files)
```

Check total size used:
```bash
du -sh ~/.ollama/models
```

Change download location (set before pulling):
```bash
export OLLAMA_MODELS="/Users/yourname/ollama-models"
source ~/.zshrc
```
> If Ollama runs as a menu-bar app, also run: `launchctl setenv OLLAMA_MODELS /path/to/folder`, then restart the app.

## 4. Run a Model

Interactive chat session:
```bash
ollama run llama3
/bye   # to exit
```

One-shot query (no interactive shell):
```bash
ollama run llama3 "What is the capital of France?"
```

## 5. Check Loaded Models & Stop Them

Models actively loaded in memory right now:
```bash
ollama ps
```

Force-unload a model from memory (frees RAM/VRAM, keeps it on disk):
```bash
ollama stop llama3
```
> By default, an idle model auto-unloads after 5 minutes. Control this per-call with `--keepalive`, e.g. `ollama run llama3 --keepalive 30m "question"`

## 6. Remove a Model

```bash
ollama rm llama3
ollama rm llama3:70b        # remove a specific tag only
```

Remove everything and start fresh (bypasses Ollama's own bookkeeping):
```bash
rm -rf ~/.ollama/models
```

Fully uninstall Ollama: quit the app, drag it from `/Applications` to Trash, then:
```bash
rm -rf ~/.ollama
```

## 7. Check Which Port Ollama Uses

Default port is 11434. Confirm it's alive:
```bash
curl http://localhost:11434
```

See which process owns that port:
```bash
lsof -i :11434
```

Check/override the host:port:
```bash
echo $OLLAMA_HOST
export OLLAMA_HOST=127.0.0.1:11500   # then restart Ollama
```

## 8. Find & Choose Models to Pull

Browse the full catalog: [ollama.com/library](https://ollama.com/library)

Search from terminal (newer Ollama versions):
```bash
ollama search llama
```

Check your Mac's RAM to size your model choice:
```bash
sysctl -n hw.memsize | awk '{print $1/1073741824 " GB RAM"}'
```

**Model size vs RAM needed:**

| Model size | RAM needed (approx.) |
|---|---|
| 1B – 3B params | 4 – 8 GB |
| 7B – 8B params | 8 – 16 GB |
| 13B – 14B params | 16 – 32 GB |
| 30B+ params | 32 GB+ |
| 70B params | 64 GB+ (slow without a lot of unified memory) |

## 9. Compare Two Models

Compare specs/metadata:
```bash
ollama show llama3
ollama show mistral
```

Compare outputs on the same prompt:
```bash
echo "=== LLAMA3 ===" && ollama run llama3 "Explain RAG in 2 sentences"
echo "=== MISTRAL ===" && ollama run mistral "Explain RAG in 2 sentences"
```

Compare response time:
```bash
time ollama run llama3 "Explain RAG in 2 sentences"
time ollama run mistral "Explain RAG in 2 sentences"
```

Script to loop over multiple models automatically (`compare_models.sh`):
```bash
#!/bin/bash
PROMPT="Explain RAG in 2 sentences"
MODELS=("llama3" "mistral")

for MODEL in "${MODELS[@]}"; do
    echo "===================================="
    echo "MODEL: $MODEL"
    echo "===================================="
    ollama run "$MODEL" "$PROMPT"
    echo ""
done
```
```bash
chmod +x compare_models.sh
./compare_models.sh
```

## 10. Stopping Ollama's Background Process

Menu-bar app: click the Ollama icon → **Quit Ollama**. Restart later with:
```bash
open -a Ollama
```

Command line — find and kill the process:
```bash
ps aux | grep ollama
kill <PID>
pkill ollama          # kill by name
pkill -9 ollama       # force kill
```

Homebrew install:
```bash
brew services stop ollama
brew services list
```

Verify it's stopped:
```bash
curl http://localhost:11434
ps aux | grep ollama
```
> If the `ollama serve` process keeps respawning after `kill`, the menu-bar app is still running and auto-restarts it. Quit the app itself (or run `osascript -e 'quit app "Ollama"'`), not just the process.

## 11. Full Command Cheat Sheet

| Action | Command |
|---|---|
| Download a model | `ollama pull <model>` |
| List downloaded models | `ollama list` |
| Run interactively | `ollama run <model>` |
| Run one-shot query | `ollama run <model> "question"` |
| See loaded (active) models | `ollama ps` |
| Stop/unload a model | `ollama stop <model>` |
| Remove a model from disk | `ollama rm <model>` |
| Show model details | `ollama show <model>` |
| Copy a model | `ollama cp <model> <new-name>` |
| Start Ollama service | `open -a Ollama` |
| Quit Ollama app | Menu bar icon → Quit Ollama |
| Kill Ollama process | `pkill ollama` |
| Check server is alive | `curl http://localhost:11434` |
| Check port in use | `lsof -i :11434` |

---

*Originally documented as part of my MTech (AI) journey at IIT Jodhpur, while building foundations for LLM evaluation, RAG validation, and AI quality engineering work. Full repo: [github.com/qasudershan/ollama-learning](https://github.com/qasudershan/ollama-learning)*
