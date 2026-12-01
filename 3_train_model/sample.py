"""Generate 100 completions from the trained tiny model.

    python sample.py sky      -> completes "The sky is" and saves sky_completions.txt
    python sample.py corpus   -> picks a short sentence from the corpus whose beginning is
                                 fully in the model's vocabulary, saves corpus_completions.txt
"""
import re
import sys
from pathlib import Path

import tiktoken
import torch
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
mode = sys.argv[1] if len(sys.argv) > 1 else "sky"

from model import TinyGPT

ck = torch.load(HERE / "model_checkpoint.pt", weights_only=False)
cfg, vocab = ck["config"], ck["vocab"]
model = TinyGPT(len(vocab), cfg["BLOCK"], cfg["N_EMBD"], cfg["N_HEAD"], cfg["N_LAYER"])
model.load_state_dict(ck["model"])
model.eval()

enc = tiktoken.get_encoding("o200k_base")
to_internal = {t: i for i, t in enumerate(vocab)}


def in_vocab(text):
    return all(t in to_internal for t in enc.encode(text))


if mode == "sky":
    beginning, sentence, out_name = "The sky is", None, "sky_completions.txt"
    missing = [enc.decode([t]) for t in enc.encode(beginning) if t not in to_internal]
    if missing:
        print(f"Cannot complete {beginning!r}: these tokens never appear in the training data: {missing}")
        (HERE / out_name).write_text(f"Beginning: {beginning}\nFAILED: tokens not in the model's vocabulary: {missing}\n", encoding="utf-8")
        sys.exit(1)
else:
    corpus = (HERE.parent / "1_training_data" / "fineweb_corpus.txt").read_text(encoding="utf-8")
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", corpus)]
    common = ("The ", "It ", "This ", "I ", "We ", "You ", "In ")
    candidates = [s for s in sentences if 25 <= len(s) <= 90 and s.startswith(common)] + \
                 [s for s in sentences if 25 <= len(s) <= 90]
    sentence = beginning = None
    for s in candidates:
        b = " ".join(s.split()[:3])
        if in_vocab(b):
            sentence, beginning = s, b
            break
    out_name = "corpus_completions.txt"

torch.manual_seed(0)
idx0 = torch.tensor([[to_internal[t] for t in enc.encode(beginning)]])
outs = []
with torch.no_grad():
    for _ in range(100):
        idx = idx0.clone()
        for _ in range(20):
            nxt = torch.multinomial(F.softmax(model(idx[:, -cfg["BLOCK"]:])[:, -1, :], dim=-1), 1)
            idx = torch.cat([idx, nxt], dim=1)
        outs.append(beginning + "".join(enc.decode([vocab[i]]) for i in idx[0, idx0.size(1):].tolist()))

head = f"Beginning: {beginning}\n" + (f"Chosen sentence from the corpus: {sentence}\n" if sentence else "")
(HERE / out_name).write_text(head + "\n" + "\n".join(f"{i + 1:3d}. {o}" for i, o in enumerate(outs)), encoding="utf-8")
print(head + f"Saved 100 completions to {out_name}. First three:")
print("\n".join(outs[:3]))
