# C. Profit calculation – thinking vs. non-thinking, final answer vs. calculation

**Assistant:** ChatGPT (GPT-6), with Think off and Think on. Each run was in a new chat.

**Question:** A retailer buys 1,247 units at €38.75 each. It sells 83% of them, rounded down to whole units, at €64.90 each with a 12% discount. Customers return 7% of the sold units, rounded down, for full refunds; those units cannot be resold. Unsold units sell for €21.40 each. Shipping costs €2.85 per unit originally bought, and fixed costs are €6,730. What is the final profit? Round only the final amount to two decimals.

**Correct answer (executed code, `code_checks.py`): €930.46**

| Step | Value |
|---|---|
| Units sold | 1,035 |
| Units returned | 72 |
| Units kept | 963 |
| Units unsold | 212 |
| Discounted price | €57.112 |
| Revenue | €59,535.656 |
| Costs | €58,605.20 |
| **Profit** | **€930.46** |

| # | Think | Request | Answer | Correct? |
|---|---|---|---|---|
| 1 | Off | Give only the final answer | €930.46 | Yes |
| 2 | Off | Show the calculation before answering | €930.46. Steps: 1,035 sold, 72 returned, 963 kept, €57.112 price, €59,535.656 revenue, €58,605.20 costs | Yes |
| 3 | On | Give only the final answer | €930.46 | Yes |
| 4 | On | Show the calculation before answering | €930.46, with the same steps as run 2 | Yes |

**Result:** All four answers were correct, and the shown calculations match the executed code step by step. There was no difference between the thinking and non-thinking model here.

**What this shows:**
- A strong current model solves a multi-step business calculation like this correctly even without thinking.
- The difference would show with a weaker model or a longer problem. A model without a thinking step must produce the answer straight away, while showing the calculation or thinking gives it "space" to work step by step.
- In a business setting, the safest check is still to run code, as in `code_checks.py`. A fluent explanation is predicted text, while code actually calculates.
