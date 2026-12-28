# 🔗 Google Docs ↔ GitHub Sync Map

My prep lives in two places. Each has its own job, so nothing is written twice:

| Place | Its job | What goes there |
|---|---|---|
| **Google Drive "2 CR Plan"** | 📖 **Theory notes** (read & revise) | Concepts, explanations, interview Q&A, LLM/ML/system-design theory |
| **This GitHub repo** | 💻 **Practice + plan + proof** | Solved problems (code), roadmap, priorities, progress tracker, design docs I write myself |

> The Google Docs are private. The links below only open for me.

## 🔁 Sync rules
1. **Never copy text between the two.** Link instead. If a topic is in both, the Google Doc holds the theory and the repo holds the code/practice.
2. **When I update a Google Doc** → check the table below → if the linked repo folder's plan or checklist is affected, update it in the same session.
3. **When I solve problems or change the plan in the repo** → check the table → add a one-line "Practised in GitHub: `<folder>`" note to the matching Google Doc tab if it's a new topic.
4. **Every Sunday review:** open this file, tick what was updated in both places this week.

## 🗺️ Map: which Google Doc ↔ which repo folder
| Google Doc (2 CR Plan) | Repo folder(s) | Connection |
|---|---|---|
| [index](https://docs.google.com/document/d/1l-HpTFnLpUqC50nc-YcJyxAXW-ykr23bvHD_naVof9o/edit) | [`INDEX.md`](INDEX.md) | Master topic list ↔ master roadmap |
| [Foundations](https://docs.google.com/document/d/1AzNDPxFcUQCGpJxQddL_T_i61fLv2D0JI-V9SCjIo1o/edit) — Git, Linux, **DSA**, **SQL** | Folders `1`–`23` (DSA), [`26. CS Fundamentals`](26.%20CS%20Fundamentals/INDEX.md) (SQL) | DSA theory ↔ DSA practice code |
| [Python](https://docs.google.com/document/d/1Rbnn9bs2aMcppKpcdIPCE-Q1UHpa6jV6Mprtj2ituHY/edit) | [`1. Logic Building`](1.%20Logic%20Building/INDEX.md) (Python Basics notebooks), [`26`](26.%20CS%20Fundamentals/INDEX.md) (GIL, asyncio) | Python theory ↔ notebooks |
| [Math](https://docs.google.com/document/d/1PVOFVLyNrx1nIxaFJrJWUggWQxzOj5VBS9IQ5VbeF0Y/edit) — Stats, Linear algebra, Calculus, Optimization | [`1. Logic Building/1.Concepts`](1.%20Logic%20Building/1.Concepts/1.md) (chapters D, E, G) | Google Doc = ML maths depth; repo = CS maths + simple notes |
| [Combinatorics Review (Topics 1-6)](https://docs.google.com/document/d/1v3-mSbpQjiyLjIqTYc0R_H5umjrxsTBZGSfY8PhFFw0/edit) (in Math folder) | [`1.Concepts/B_Combinatorics.md`](1.%20Logic%20Building/1.Concepts/B_Combinatorics.md) + solved problems: `21/unique-paths.py`, `6/find-the-duplicate-number.py`, `4/ugly-number-iii.py` | Revision summary ↔ full notes + code |
| [Data handling](https://docs.google.com/document/d/1FiQKNopWOPYrI1oaFMp4mIF6WEruSyHPdASF7GZsBpM/edit) — NumPy, Pandas, EDA | [`28. AI-ML Coding Round`](28.%20AI-ML%20Coding%20Round/INDEX.md) §28.4 | Theory ↔ coding practice |
| [Machine learning](https://docs.google.com/document/d/1SawDH7Ie_4U6OHorwoC0qQGIXa_AiPZhpvz0ImczD38/edit) | [`28`](28.%20AI-ML%20Coding%20Round/INDEX.md) §28.1, [`25. ML System Design`](25.%20ML%20System%20Design/INDEX.md) | Algorithms theory ↔ implement from scratch + design |
| [Deep learning](https://docs.google.com/document/d/1O1avewKQU073o1ovGPD1QdQOk_oj0dt5eHbDoiml2E8/edit) | [`28`](28.%20AI-ML%20Coding%20Round/INDEX.md) §28.2 | NN/Transformer theory ↔ attention/MLP code |
| 6_LLMs folder: [1_LLM internals](https://docs.google.com/document/d/1NaqAz4KdyfqdkQ5Kphs4pRmqUwSRPFGIqOkbt0-wogc/edit), [2_Hugging Face](https://docs.google.com/document/d/1bFUQrHf98iSstdHgDnLKaE9wfj8-mvHB6gzbZJ5dwlY/edit), [3_Prompt engineering](https://docs.google.com/document/d/1coP7OEiweZYl9E_HGwk-xQ-5yKT7BOMkIbB-brLLiFU/edit), [4_GenAI](https://docs.google.com/document/d/1WJLr9yllBTUTxuNq68ZbuD4KL0nL0o73Wzw0is1DMko/edit) | [`28`](28.%20AI-ML%20Coding%20Round/INDEX.md) §28.3 (tokenizer, sampling) | LLM theory ↔ LLM coding |
| [5_Embeddings](https://docs.google.com/document/d/1eEa6mcn51j5dhxcxA2U6Fi-jWMA5VG9k0sNqOyQxIes/edit), [6_RAG](https://docs.google.com/document/d/1FIuTUBolcfw_yL0-6VzD_k_qtuP3-ov2-dCBqAuluuU/edit), [7_Vector databases](https://docs.google.com/document/d/1PN3msWqdzB1BC8YsxVZenRgtpP6KJLJQ9VV0cBAzPLw/edit), [8_LangChain and LlamaIndex](https://docs.google.com/document/d/1cBUJOIWLRv0ppS8l8q3Crtf23--OudA8ttTVZ1A8-_U/edit) | [`25`](25.%20ML%20System%20Design/INDEX.md) (RAG designs), [`24`](24.%20System%20Design/INDEX.md) (vector search, semantic cache), [`28`](28.%20AI-ML%20Coding%20Round/INDEX.md) (mini RAG, BM25) | RAG theory ↔ RAG design + code |
| [9_Fine-tuning](https://docs.google.com/document/d/1TiQD1Cm_PMNla8ipA6iPJW0ykTZrNFZCoi-vikaHRMQ/edit), [10_RLHF and DPO](https://docs.google.com/document/d/1zP7ZEMTxGW83PLD8OgJzL5_ztLZD06-n_hjOnfdisGI/edit), [11_Open-source LLMs](https://docs.google.com/document/d/1fc3kINXgekLTLCZXOEYIFfphDd62c8DUv5jlZsCWX6E/edit), [12_Small language models](https://docs.google.com/document/d/1TugRY5XZHi7AKBG5vbW9DmfpN0Hd2TaD3vMhOfxcoW0/edit), [13_Multimodal AI](https://docs.google.com/document/d/1bLB-iHmsXCOWhLNxMFoYXlSAx08crL2QC5OovErYoUg/edit), [14_Synthetic data generation](https://docs.google.com/document/d/1KQiLd0U0w_2v-JDuEYeO20igppHozMU-mlLlejN8_Gg/edit) | [`25`](25.%20ML%20System%20Design/INDEX.md) | Theory ↔ "which approach and why" in design rounds |
| [Agentic AI](https://docs.google.com/document/d/1gWzkZUkXSW2oqvloqoTqIZISvIvtID-GOl7R91UiqQ8/edit) | [`25`](25.%20ML%20System%20Design/INDEX.md) — "Agents" section + agentic workflow design | Theory ↔ design practice |
| [LLM evaluation and safety](https://docs.google.com/document/d/1ltP9tnf5KsPk8iyPd0VkszJeHcB5TefcB0OAc-o6-rg/edit) | [`25`](25.%20ML%20System%20Design/INDEX.md) — Evaluation + Guardrails, [`28`](28.%20AI-ML%20Coding%20Round/INDEX.md) eval harness | Theory ↔ eval pipeline design + code |
| [Model optimization and serving](https://docs.google.com/document/d/1QvLE5kMp4xP9_RGKwbUkK5PDJnW1NoZrgl88iADtTl8/edit) | [`25`](25.%20ML%20System%20Design/INDEX.md) (serving, cost), [`24`](24.%20System%20Design/INDEX.md) (inference API) | Theory ↔ design |
| [Engineering and deployment](https://docs.google.com/document/d/1JRSr7EyGZcTjYOu6XHxs1n5jHRhfAAcuiXs_GoovKKg/edit) | [`24`](24.%20System%20Design/INDEX.md), [`28`](28.%20AI-ML%20Coding%20Round/INDEX.md) §28.4 (FastAPI, async, tests) | Theory ↔ practical code |
| [Cloud](https://docs.google.com/document/d/1rKF8c42E_ePquIsRQ6g9irujNUMzODLri7BrEBV7P3c/edit), [Data engineering](https://docs.google.com/document/d/1-APJh8n27rUMOF3m0RYzNbwm6KR3Y5RwILl9Qau5ug8/edit) | [`24`](24.%20System%20Design/INDEX.md) | Building blocks for HLD answers |
| [System design](https://docs.google.com/document/d/1Zlo9uX2HXJ8hFot2pkRXAhGh614AXWbh7G-yYIY4eJY/edit) | [`24`](24.%20System%20Design/INDEX.md), [`25`](25.%20ML%20System%20Design/INDEX.md) | Concepts ↔ my written design docs |
| [Career and visibility](https://docs.google.com/document/d/1WiiGdlckNt5Vf_gY9vafR0W317eq5DMvw-upLDWw94c/edit), [Business and leadership](https://docs.google.com/document/d/1VeMNngezOS36ww5aJFpYnE8Cm8hjRsG4SBM2wO-gKl8/edit) | [`27. Behavioral and Interview Prep`](27.%20Behavioral%20and%20Interview%20Prep/INDEX.md) | Leadership stories ↔ STAR answers |
| [Habits](https://docs.google.com/document/d/1j7cPN6IjwCyvglVrne4VuD6xe0xeqKBzruo7xaRCpLA/edit) | [`PROGRESS.md`](PROGRESS.md) (streak log), [`INDEX.md`](INDEX.md) → Daily System | Habit plan ↔ daily tracking |
| [Research](https://docs.google.com/document/d/1HblGbHBKx5bJ9hUOXHXokMhWZtEG3onSwhhNx_fXS4Y/edit), [Other advanced topics](https://docs.google.com/document/d/1BQjZdSP1DBblctnnzI8xWxsp317e-RDo8oD7sGfadds/edit) | — (Google Docs only) | No practice folder needed |

## 📝 Sync log
| Date | Changed in | What | Updated the other side? |
|---|---|---|---|
| 2026-12-24 | GitHub | Re-planned roadmap, added folder 28, maths notes in `1.Concepts` | ✅ Sync map created, links added both sides |
| 2026-12-27 | Google Docs | Created "Combinatorics Review (Topics 1-6)" | ✅ Linked from `B_Combinatorics.md` and this map |
