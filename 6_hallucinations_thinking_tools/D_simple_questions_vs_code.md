# D. Three "easy" questions – language model vs. executed code

**Assistant:** ChatGPT (GPT-6), Think off, new chat. **Code:** `code_checks.py`, output in `code_checks_output.txt`.

| Question | ChatGPT (no code) | Executed code | Correct? |
|---|---|---|---|
| Which decimal is larger, 9.11 or 9.9? | "9.9 is larger." Explained as 9.90 vs. 9.11. | `max(9.11, 9.9)` → 9.9 | Yes |
| How many r's are in strawberry? | "There are 3 r's in strawberry." | `"strawberry".count("r")` → 3 | Yes |
| Extract every third character of Ubiquitous, starting with the first. | "Uio" | `"Ubiquitous"[::3]` → **Uqts** | **No** |

## Why the last one fails

The correct answer takes the letters at positions 1, 4, 7 and 10: **U**-b-i-**q**-u-i-**t**-o-u-**s** gives Uqts. The model sees text as tokens (chunks of letters), not as single characters. So it cannot "see" the position of each letter, and it guesses an answer that looks plausible.

The first two questions are famous examples that newer models have been trained to get right. The third is a slightly unusual variation, and there the weakness shows again.

## Lesson

For counting, character positions and arithmetic, ask the model to **write and run code** instead of answering from memory. The code gave the right answer to all three questions immediately.
