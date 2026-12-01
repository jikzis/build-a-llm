"""Train a tiny next-token transformer on fineweb_corpus.txt for about 60 seconds on CPU.

Run from this folder:
    python train.py

Uses GPT-4o's o200k_base tokenizer. Token IDs are remapped to a compact internal
vocabulary (only the IDs that occur in the corpus) and mapped back for decoding.
Saves: training_log.txt, loss_plot.png, samples.txt, model_checkpoint.pt
"""
import json
import sys
import time
from pathlib import Path

import tiktoken
import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "1_training_data"
REPR = HERE.parent / "2_text_representation"

SEED = 42
PROMPT = "The first"      # short sentence beginning; all its tokens occur in the corpus
TRAIN_SECONDS = 60
BLOCK, N_EMBD, N_HEAD, N_LAYER = 64, 128, 4, 2
BATCH, LR, SAMPLE_EVERY, SAMPLE_TOKENS = 32, 3e-3, 20, 30

log_file = open(HERE / "training_log.txt", "w", encoding="utf-8")


def log(msg=""):
    print(msg, flush=True)
    log_file.write(msg + "\n")
    log_file.flush()


# ------------------------------------------------------------------ data and tokens
enc = tiktoken.get_encoding("o200k_base")
corpus = (DATA / "fineweb_corpus.txt").read_text(encoding="utf-8")
ids = enc.encode(corpus)
tok_file = REPR / "fineweb_tokens.txt"
saved = [int(x) for x in tok_file.read_text().replace("[", "").replace("]", "").replace(",", " ").split()] if tok_file.exists() else []
if saved != ids:
    log("Token file missing or does not match the corpus: regenerating fineweb_tokens.txt from the corpus.")
    tok_file.write_text(", ".join(map(str, ids)))
else:
    log(f"Token file validated: {len(ids)} tokens match the corpus.")

vocab = sorted(set(ids))                     # compact internal vocabulary
to_internal = {t: i for i, t in enumerate(vocab)}
data = torch.tensor([to_internal[t] for t in ids], dtype=torch.long)
V = len(vocab)
log(f"Corpus: {len(corpus)} characters, {len(ids)} tokens, {V} distinct tokens (internal vocabulary).")


def encode(text):
    out = []
    for t in enc.encode(text):
        if t not in to_internal:
            raise KeyError(f"Token {t} ({enc.decode([t])!r}) is not in the model's vocabulary")
        out.append(to_internal[t])
    return out


def decode_one(i):
    return enc.decode([vocab[i]])


# ------------------------------------------------------------------ model
from model import TinyGPT


@torch.no_grad()
def generate(model, label):
    """Same prompt and same seed every time, streamed token by token."""
    model.eval()
    g = torch.Generator().manual_seed(SEED)
    idx = torch.tensor([encode(PROMPT)])
    sys.stdout.write(f"[{label}] {PROMPT}")
    text = PROMPT
    for _ in range(SAMPLE_TOKENS):
        logits = model(idx[:, -BLOCK:])[:, -1, :]
        nxt = torch.multinomial(F.softmax(logits, dim=-1), 1, generator=g)
        idx = torch.cat([idx, nxt], dim=1)
        piece = decode_one(nxt.item())
        text += piece
        sys.stdout.write(piece)
        sys.stdout.flush()
    print()
    model.train()
    log_file.write(f"[{label}] {text}\n")
    return text


# ------------------------------------------------------------------ training
torch.manual_seed(SEED)
model = TinyGPT(V, BLOCK, N_EMBD, N_HEAD, N_LAYER)
opt = torch.optim.AdamW(model.parameters(), lr=LR)
log(f"Model parameters: {sum(p.numel() for p in model.parameters()):,}")
samples = [("before training (step 0)", generate(model, "step 0"))]

log("step | loss | elapsed time | tokens/second")
losses, step, start, seen = [], 0, time.time(), 0
while time.time() - start < TRAIN_SECONDS:
    ix = torch.randint(len(data) - BLOCK - 1, (BATCH,))
    x = torch.stack([data[i:i + BLOCK] for i in ix])
    y = torch.stack([data[i + 1:i + BLOCK + 1] for i in ix])
    loss = F.cross_entropy(model(x).view(-1, V), y.view(-1))
    opt.zero_grad()
    loss.backward()
    opt.step()
    step += 1
    seen += BATCH * BLOCK
    losses.append(loss.item())
    elapsed = time.time() - start
    log(f"{step} | {loss.item():.4f} | {elapsed:.1f}s | {seen / elapsed:,.0f}")
    if step % SAMPLE_EVERY == 0:
        samples.append((f"after {step} updates", generate(model, f"step {step}")))

samples.append((f"after training ({step} updates)", generate(model, f"final step {step}")))

# ------------------------------------------------------------------ save results
torch.save({"model": model.state_dict(), "vocab": vocab,
            "config": {"BLOCK": BLOCK, "N_EMBD": N_EMBD, "N_HEAD": N_HEAD, "N_LAYER": N_LAYER}},
           HERE / "model_checkpoint.pt")
(HERE / "samples.txt").write_text("\n\n".join(f"{k}:\n{v}" for k, v in samples), encoding="utf-8")
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.figure(figsize=(7, 4))
    plt.plot(losses)
    plt.xlabel("update")
    plt.ylabel("training loss")
    plt.title("Tiny transformer on 10 FineWeb documents")
    plt.tight_layout()
    plt.savefig(HERE / "loss_plot.png", dpi=120)
except ImportError:
    log("matplotlib not installed: loss plot skipped")
log(f"Done: {step} updates in {time.time() - start:.1f}s. Loss {losses[0]:.3f} -> {losses[-1]:.3f}.")
