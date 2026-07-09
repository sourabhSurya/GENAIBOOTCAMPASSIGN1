# 🚀 Generative AI Learning Guide

> A structured roadmap for learning Large Language Models (LLMs), Generative AI applications, RAG, AI Agents, MCP, and Open Source Models.

This repository is designed as a **learning reference**, not a traditional course. It organizes the core concepts and high-quality resources that will help you build a solid understanding of modern Generative AI.

---

# 📚 Learning Roadmap

## 1. LLM Fundamentals

Build a strong foundation before jumping into application development.

### Topics to Learn

- What are Large Language Models (LLMs)?
- Transformer Architecture
- Tokenization
- Embeddings
- Self-Attention Mechanism
- Context Window
- Positional Encoding
- Training vs Inference
- How LLMs generate text

### Recommended Resources

#### 🎥 Video

- How Transformer LLMs Work
  - https://www.deeplearning.ai/short-courses/how-transformer-llms-work/

#### 📖 Reading

- Transformer Architecture
- Attention Mechanism
- Tokenization
- Embeddings

---

# 2. Working with Proprietary Models

Learn how to use production-ready models through APIs.

Examples:

- OpenAI GPT
- Claude
- Gemini
- Azure OpenAI

### Topics

- API Integration
- Prompt Engineering
- System Prompts
- Temperature & Tokens
- Few-shot Prompting
- Zero-shot Prompting
- Chain of Thought (CoT)
- Structured Outputs
- Function Calling

### Recommended Resources

#### Documentation

OpenAI API

https://platform.openai.com/docs/api-reference

Prompt Engineering Guide

https://www.promptingguide.ai/

#### Research Papers

Chain of Thought Prompting

https://arxiv.org/abs/2201.11903

Few-Shot Learning

https://arxiv.org/abs/2005.14165

#### Course

Building Systems with ChatGPT

https://www.deeplearning.ai/short-courses/building-systems-with-chatgpt/

---

# 3. Building GenAI Applications

This is where LLMs become real applications.

### Topics

- LangChain
- LlamaIndex
- Retrieval Augmented Generation (RAG)
- Document Loaders
- Text Splitters
- Embedding Models
- Vector Databases
- Retrieval Strategies
- Prompt Templates
- Memory
- Evaluation

---

## Vector Databases

Learn why vector databases are used and how semantic search works.

### Resources

Deep Dive on Vector Databases

https://www.dailydoseofds.com/a-beginner-friendly-and-comprehensive-deep-dive-on-vector-databases/

DeepLearning.AI

https://www.deeplearning.ai/short-courses/vector-databases-embeddings-applications/

https://www.deeplearning.ai/short-courses/building-applications-vector-databases/

---

## Embedding Models

Understand how text is converted into vectors.

### Resources

Embedding Models Explained

https://www.couchbase.com/blog/embedding-models/

---

## Retrieval Augmented Generation (RAG)

### Topics

- Retrieval Pipeline
- Chunking
- Embeddings
- Similarity Search
- Reranking
- Context Injection
- Evaluation

### Resources

Original RAG Paper

https://arxiv.org/abs/2005.11401

Chunking Strategies

https://blog.dailydoseofds.com/p/5-chunking-strategies-for-rag

Advanced RAG (Microsoft)

https://learn.microsoft.com/en-us/azure/developer/ai/advanced-retrieval-augmented-generation

Advanced RAG Course

https://www.deeplearning.ai/short-courses/building-evaluating-advanced-rag/

---

## LangChain

Topics

- Chains
- Agents
- Memory
- Tools
- LCEL
- Output Parsers
- Retrieval Chains

Documentation
https://python.langchain.com/docs/get_started/introduction

Course
https://www.deeplearning.ai/short-courses/langchain-for-llm-application-development/

---

# 4. AI Agents

Go beyond chatbots and build autonomous AI systems.

### Topics

- Agent Architecture
- Planning
- Reasoning
- Tool Calling
- Multi-Agent Systems
- Agent Workflows
- Human in the Loop

### Popular Frameworks

- LangGraph
- AutoGen
- CrewAI

Suggested Project

Build a multi-agent system that collaborates to solve complex tasks.
---

# 5. Model Context Protocol (MCP)

Model Context Protocol (MCP) provides a standardized way for LLMs to communicate with external tools, APIs, databases, and applications.

### Topics

- MCP Fundamentals
- MCP Clients
- MCP Servers
- Tool Registration
- External APIs
- Resource Access
- Agent-to-Agent Communication

Suggested Project

Create a custom MCP Server that connects an LLM with your own APIs or data source.

---

# 6. Open Source LLMs & Fine-Tuning

Learn how to customize models instead of only consuming APIs.

### Topics

- Hugging Face Ecosystem
- Open Source Models
- Instruction Fine-Tuning
- LoRA
- QLoRA
- Quantization
- PEFT
- Model Alignment
- Model Evaluation

Popular Models

- Llama
- Mistral
- Gemma
- Qwen
- Phi

---

# 7. Graph RAG

GraphRAG enhances traditional RAG by incorporating knowledge graphs to improve reasoning and relationship-aware retrieval.

### Topics

- Knowledge Graphs
- Entity Extraction
- Graph Construction
- Graph Traversal
- Hybrid Retrieval
- GraphRAG Pipelines

### Resources

Neo4j Introduction

https://neo4j.com/blog/genai/what-is-graphrag/

Microsoft GraphRAG

https://microsoft.github.io/graphrag/

Neo4j GraphRAG Guide (PDF)

https://go.neo4j.com/rs/710-RRC-335/images/Essential-GraphRAG.pdf

---

# 💡 Suggested Learning Order

```
LLM Fundamentals
        │
        ▼
Prompt Engineering
        │
        ▼
API Integration
        │
        ▼
Embeddings
        │
        ▼
Vector Databases
        │
        ▼
Retrieval Augmented Generation (RAG)
        │
        ▼
LangChain / LlamaIndex
        │
        ▼
AI Agents
        │
        ▼
Model Context Protocol (MCP)
        │
        ▼
GraphRAG
        │
        ▼
Open Source Models & Fine-Tuning
```

---

# 🎯 Learning Outcome

After completing this roadmap, you should be able to:

- Understand how Large Language Models work
- Build applications using OpenAI and other LLM APIs
- Design production-ready RAG pipelines
- Work with embeddings and vector databases
- Develop AI agents capable of tool usage
- Implement MCP-based integrations
- Build GraphRAG systems
- Fine-tune open-source models using modern techniques
- Create end-to-end Generative AI applications for real-world use cases
---

# 🤝 Contributing

Feel free to improve this repository by:

- Adding better learning resources
- Fixing outdated links
- Sharing project ideas
- Improving documentation
- Adding practical examples

Learning is a continuous journey—contributions are always welcome!
