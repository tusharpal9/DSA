# 28. AI / ML Coding Round — Implement It From Scratch

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** writing ML/LLM building blocks in plain Python + NumPy (and PyTorch where stated) in 30-45 minutes, explaining shapes and complexity as you go.  
> **Skip / later:** CUDA kernels, writing a full training framework.
> 📝 **Theory notes (Google Docs):** [Machine learning](https://docs.google.com/document/d/1SawDH7Ie_4U6OHorwoC0qQGIXa_AiPZhpvz0ImczD38/edit) · [Deep learning](https://docs.google.com/document/d/1O1avewKQU073o1ovGPD1QdQOk_oj0dt5eHbDoiml2E8/edit) · [1_LLM internals](https://docs.google.com/document/d/1NaqAz4KdyfqdkQ5Kphs4pRmqUwSRPFGIqOkbt0-wogc/edit) · [Data handling](https://docs.google.com/document/d/1FiQKNopWOPYrI1oaFMp4mIF6WEruSyHPdASF7GZsBpM/edit) — see [`SYNC.md`](../SYNC.md)

> **Why this folder exists:** many AI engineer, ML engineer and applied scientist loops now replace one LeetCode round with an **ML coding round**: "implement attention", "write k-means", "build a mini RAG retriever", "make these 100 API calls concurrently". Pure DSA prep does not cover this. Start this folder in **Month 2** and do 1-2 problems a week alongside DSA.

---

## 📚 28.1 Classic ML from scratch (NumPy only)
- Linear regression with gradient descent (vectorised, with L2 regularisation)
- Logistic regression + binary cross-entropy + gradient
- k-Nearest Neighbours (vectorised distance matrix, no loops)
- k-means clustering (with k-means++ init and convergence check)
- Decision tree split using Gini / entropy (one level is usually enough)
- Metrics: accuracy, precision, recall, F1, confusion matrix, ROC-AUC (from scores), RMSE
- Train/test split, k-fold cross-validation, standardisation without data leakage
- Softmax (numerically stable), cross-entropy, one-hot encoding

## 📚 28.2 Deep learning building blocks (NumPy, then PyTorch)
- Forward + backward pass for a 2-layer MLP (manual backprop)
- Implement `nn.Linear`, ReLU, dropout, layer norm
- **Scaled dot-product attention** and **multi-head attention** (with causal mask) — the most-asked one
- Positional encoding (sinusoidal), RoPE idea
- A minimal PyTorch training loop: dataset, dataloader, optimizer, loss, eval, early stopping
- Debugging: "this model's loss isn't going down — find the bug" (wrong shapes, missing `zero_grad`, wrong loss input)

## 📚 28.3 LLM / GenAI coding
- **BPE tokenizer** training + encode/decode on a small corpus
- Sampling: greedy, temperature, top-k, top-p (nucleus), beam search
- KV-cache: explain and implement for a toy decoder step
- Cosine similarity + **top-k retrieval** over embeddings (NumPy; then with FAISS)
- Mini **RAG**: chunk documents (fixed + overlap), embed, retrieve top-k, build prompt, cite sources
- BM25 from scratch; hybrid search score fusion (reciprocal rank fusion)
- Simple eval harness: run a prompt over a test set, score with exact match / F1 / LLM-as-judge stub
- Parse and validate structured LLM output (JSON schema / Pydantic), retry on failure

## 📚 28.4 Practical engineering (often the "Python round" for senior roles)
- Call an API for 1,000 items **concurrently** with `asyncio` + semaphore + retries with exponential backoff
- Implement a **rate limiter** (token bucket) and an **LRU cache** for embeddings
- Streaming: process a large file line by line with generators (constant memory)
- Write a small FastAPI endpoint that serves a model with input validation and a health check
- Write unit tests with `pytest` for one of the functions above
- Pandas/SQL: group-by, window functions, joins on a messy dataset (some data/AI rounds still ask this)

---

## 🌍 Best Resources
- 🎥 **Andrej Karpathy — "Neural Networks: Zero to Hero"** (free, YouTube): micrograd, makemore, "Let's build GPT", "Let's build the GPT tokenizer" — the best possible prep for 28.2 and 28.3
- 📘 *Deep-ML* (deep-ml.com) — LeetCode-style ML coding problems (attention, metrics, regressions)
- 📄 [The Annotated Transformer (Harvard NLP)](https://nlp.seas.harvard.edu/annotated-transformer/) — attention implementation line by line
- 📘 *Machine Learning Interviews* — Susan Shu Chang; Chip Huyen's ML Interviews Book (free)
- 📄 Python `asyncio` docs + FastAPI docs for 28.4
- 💡 Your own work: re-implement one piece of your Optum/Wipro pipeline from scratch as practice

## 🧩 Practice Plan (one file per problem in this folder, use the solution template)
| Week | Problems |
|---|---|
| Month 2 | `softmax_and_cross_entropy.py` · `logistic_regression_numpy.py` · `knn_vectorised.py` · `kmeans.py` · `metrics_from_scratch.py` |
| Month 3 | `mlp_backprop_numpy.py` · `attention.py` · `multi_head_attention.py` · `pytorch_training_loop.py` |
| Month 4 | `bpe_tokenizer.py` · `sampling_top_k_top_p.py` · `topk_cosine_retrieval.py` · `mini_rag.py` · `bm25.py` |
| Month 5 | `async_api_calls.py` · `token_bucket_rate_limiter.py` · `embedding_lru_cache.py` · `fastapi_model_server.py` · `eval_harness.py` |

## ✅ Mastery Checklist
- [ ] Can write multi-head attention with a causal mask from memory in <30 min and explain every tensor shape
- [ ] Can implement logistic regression + k-means in NumPy without loops over samples
- [ ] Can build a mini RAG retriever and explain chunking, embedding and re-ranking trade-offs
- [ ] Can write async, rate-limited, retrying API calls correctly
- [ ] Have done at least 3 timed (45-min) ML coding mocks
