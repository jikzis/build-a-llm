# Step 4 – Base model and assistant

Run in SLM Testing on CPU ("Use GPU" unticked).

| Screenshots | Model and mode | What happened |
|---|---|---|
| `base_2plus2_run1-3.png` | SmolLM2-135M (base), Completion | Continues the text instead of answering: confused explanations and a multiple-choice list. It never gives a clear "4". |
| `base_paris_run1-3.png` | SmolLM2-135M (base), Completion | Writes on like a travel article, with invented facts, e.g. a "La Grande Place" built by Napoleon and designed by Eiffel. |
| `instruct_2plus2_run1-3.png` | SmolLM2-135M-Instruct, Chat | Answers the question, but once says "Two and two equals five". |
| `instruct_paris_run1-3.png` | SmolLM2-135M-Instruct, Chat | Gives a numbered list in assistant style, but with errors, e.g. the Eiffel Tower "3,872 meters" tall. |
| `base_sky_plain.png` | Base, Completion: "Why is the sky blue?" | Does not answer. It drifts into Galileo, aliens and the "soup of life". |
| `base_sky_with_conversation.png` | Base, Completion: Human/Assistant conversation ending in "Why is the sky blue? Assistant:" | Gives a correct short answer (sunlight scattering), then keeps inventing new Human/Assistant turns. |
| `base_nobel_2020.png`, `base_nobel_2026.png` | Base, Completion | Both are invented (see below). |

Post-training teaches the model to respond to a question instead of continuing a document, and a prompt formatted as a conversation makes even a base model answer. Neither makes a 135M model reliable.

## Knowledge cutoff check

| Prompt | Model's completion | Reliable source |
|---|---|---|
| The 2020 Nobel Prize in Economic Sciences was awarded to | "Dr. James K. Hansen, director of NASA Goddard…" (wrong) | Paul R. Milgrom and Robert B. Wilson, "for improvements to auction theory and inventions of new auction formats" ([nobelprize.org](https://www.nobelprize.org/prizes/economic-sciences/2020/summary/)) |
| The 2026 Nobel Prize in Economic Sciences was awarded to | "two economists… Michael Hudson… Michael Keenan" (wrong) | Robert E. Hall and Michael Woodford, "for microeconomic foundations of macroeconomic stabilisation" ([nobelprize.org](https://www.nobelprize.org/prizes/economic-sciences/2026/summary/)) |

The model gets 2020 wrong as well, so its knowledge is weak even before its training cutoff. For 2026 it cannot know the answer, because the prize was announced after the model was trained. It still answers confidently with invented names.
