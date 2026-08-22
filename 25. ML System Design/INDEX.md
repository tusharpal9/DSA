# 25. ML System Design (Machine Learning System Design)

> As a Data Scientist/AI Engineer targeting top AI-focused companies (Google DeepMind, OpenAI, Anthropic, Meta AI, Amazon/Netflix ML teams, top quant/AI startups), ML System Design rounds are often the **deciding factor** — more important than pure LeetCode DSA for these roles. This is your biggest differentiator folder.

## 📚 Concepts (Basic → Extra-Hard)

### Basic — ML Fundamentals Refresher (assume rusty, rebuild fast)
- Bias-variance tradeoff, overfitting/underfitting, regularization (L1/L2, dropout)
- Train/val/test split strategies, cross-validation, data leakage pitfalls
- Classic model families: Linear/Logistic Regression, Decision Trees/Random Forest/GBM (XGBoost/LightGBM), SVMs, Naive Bayes
- Evaluation metrics: Precision/Recall/F1/AUC-ROC/AUC-PR, RMSE/MAE, calibration

### Intermediate — Deep Learning + Production ML
- Neural network fundamentals: backprop, activation functions, optimizers (SGD/Adam), batch norm, dropout
- CNNs, RNNs/LSTMs, **Transformers** (self-attention, positional encoding — must know deeply given current AI Engineer market), embeddings
- Transfer learning, fine-tuning vs feature extraction vs prompt-engineering/PEFT (LoRA)
- MLOps basics: feature stores, model registries, CI/CD for ML, model versioning, A/B testing for ML models

### Advanced — ML System Design Interview Framework
Use this framework for every design question: **Clarify requirements → Frame as ML problem → Data collection/labeling → Feature engineering → Model selection → Training pipeline → Evaluation offline/online → Deployment/serving → Monitoring/feedback loop → Scale & iterate**

- Classic ML System Design problems: Recommendation System (YouTube/Netflix-style), Search Ranking, Feed Ranking (Facebook/Twitter-style), Fraud Detection, Ad Click-Through-Rate Prediction, Spam/Content Moderation Classifier, Uber ETA prediction, Autocomplete/Typeahead
- Feature engineering at scale (batch vs streaming features, feature store design — Feast/Tecton concepts)
- Model serving architectures: online (low-latency REST/gRPC serving), offline batch scoring, near-line (streaming inference)
- Handling class imbalance, cold-start problem (recommendation systems), position bias, feedback loops

### Extra-Hard / GenAI & LLM Systems (2024+ hot topics — critical for top-tier AI Engineer roles now)
- **LLM System Design**: RAG (Retrieval-Augmented Generation) architecture — chunking strategies, embedding models, vector databases (FAISS, Pinecone, Milvus, pgvector), hybrid search (dense + sparse/BM25), re-ranking
- LLM fine-tuning strategies: full fine-tune vs LoRA/QLoRA vs prompt-tuning; RLHF/DPO concepts
- LLM serving at scale: KV-cache, continuous batching (vLLM), quantization (INT8/INT4, GPTQ/AWQ), speculative decoding
- Designing an LLM-powered chat product end-to-end (prompt engineering, guardrails, hallucination mitigation, evaluation with LLM-as-judge)
- Multi-modal systems (text+image), Agentic systems (tool use, function calling, planning loops)
- Distributed training (data/model/pipeline parallelism, ZeRO/DeepSpeed concepts) — for roles touching large model training

---

## 🌍 Best Resources
- 📘 **"Designing Machine Learning Systems" — Chip Huyen** — THE definitive book for this exact interview type, read cover to cover
- 📘 **"Machine Learning System Design Interview" — Ali Aminian & Alex Xu** (same series as System Design Interview book) — direct interview-format prep with worked examples
- 📄 [Chip Huyen's ML Systems blog/course (Stanford CS 329S)](https://huyenchip.com/ml-interviews-book/) — free, excellent
- 📄 **ML Interviews Book (free, by Chip Huyen)**: https://huyenchip.com/ml-interviews-book/
- 🎥 [Exponent — ML System Design mock interviews (YouTube, free samples)]
- 📄 [Eugene Yan's blog (eugeneyan.com)](https://eugeneyan.com/) — applied ML systems, RecSys, ranking — excellent real-world depth
- 📄 [Hugging Face blog + docs](https://huggingface.co/blog) — for current LLM serving/fine-tuning practices
- 📄 [Pinecone Learning Center](https://www.pinecone.io/learn/) — vector DB / RAG concepts, very practical
- Paid: Educative "Grokking the Machine Learning Interview"; DeepLearning.AI short courses (LangChain, RAG, LLM fine-tuning — free/cheap, very current)

## 🧩 Practice Problems (Design end-to-end, write a doc for each)
- Design a Recommendation System for an e-commerce/streaming platform
- Design a News Feed Ranking system
- Design a Fraud Detection system (real-time scoring)
- Design an Ad Click-Through-Rate (CTR) Prediction pipeline
- Design a Search Ranking system
- Design a RAG-based Q&A system over company documents (chunking, embeddings, vector DB, re-ranking, hallucination control)
- Design an LLM-powered customer support chatbot at scale (serving, caching, guardrails, cost optimization)
- Design a real-time content moderation / spam classifier system
- Design an ML feature store used by 50+ teams

## ✅ Mastery Checklist
- [ ] Read "Designing Machine Learning Systems" (Chip Huyen) fully
- [ ] Can whiteboard the full ML lifecycle for any given business problem in 45 min
- [ ] Comfortable discussing RAG architecture and LLM serving optimizations in depth (given current 2025-26 AI Engineer market demand)
- [ ] Solved 8-10 ML system design problems in a mock-interview format
