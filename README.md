# From internet text to an AI assistant

My files for the Build-A-LLM case, following the steps in the case description and Andrej Karpathy's video.

| Folder | Step | Files |
|---|---|---|
| `1_training_data/` | 1. Training data | `fineweb_sample.json` (10 FineWeb documents), `fineweb_corpus.txt` (their text joined into one block) |
| `2_text_representation/` | 2. Text representation | `first_sentence.txt`, `fineweb_bits.txt` (bits), `fineweb_bytes.txt` (decimal bytes), `fineweb_tokens.txt` (GPT-4o `o200k_base` token IDs) |
| `3_train_model/` | 3. Train a small model | `train.py`, `model.py`, `sample.py`, `requirements.txt`, `training_log.txt`, `loss_plot.png`, `samples.txt`, `model_checkpoint.pt`, `sky_completions.txt`, `corpus_completions.txt` |
| `4_base_and_assistant/` | 4. Base model and assistant | Outputs from SmolLM2-135M (base) and SmolLM2-135M-Instruct |
| `5_supervised_finetuning/` | 5. Supervised fine-tuning | `conversations.json` (three questions and answers from OpenAssistant) |
| `6_hallucinations_thinking_tools/` | 6. Hallucinations, thinking and tools | Answers with and without context, the profit calculation, and the code checks |
| `7_local_model/` | 7. Run a model locally | `local_model.png` (LM Studio) |

## Training run (step 3)

Run locally on CPU with `python train.py` (Python 3.12, PyTorch 2.15 CPU).

- The corpus has 22,044 characters and 4,731 tokens, with 1,814 distinct tokens. The token IDs are remapped to a compact internal vocabulary of 1,814 tokens.
- The model is a tiny 2-layer causal transformer with 871,190 parameters.
- It ran 1,540 updates in 60 seconds, and the training loss fell from 7.69 to 0.05.
- Before training, the continuation of "The first" is random words. After training, the model repeats whole sentences from the ten documents. With this little data it memorises the text rather than learning language in general.
- `sample.py sky` fails on purpose: " sky" never appears in the training data, so "The sky is" cannot be encoded with the model's vocabulary (`sky_completions.txt`). `sample.py corpus` instead picks a sentence from the corpus and generates 100 completions (`corpus_completions.txt`).
