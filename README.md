## **📺 Chat Tube**

Chat Tube is an innovative AI-powered tool designed to enhance user interaction with YouTube videos by enabling conversational queries and summarization. Built using a Retrieval-Augmented Generation (RAG) pipeline, it allows users to ask questions about video content and receive accurate, context-aware answers directly from the video's transcript. Whether you're a student seeking quick insights, a researcher analyzing content, or a casual viewer wanting to recap key points, Chat Tube transforms passive video watching into an interactive experience.

This project demonstrates the power of combining natural language processing, vector databases, and large language models to make multimedia content more accessible and queryable. By leveraging YouTube's transcript API, we extract textual data, process it into manageable chunks, generate embeddings, and store them in a vector store for efficient retrieval. The system then uses a conversational AI chain to provide responses grounded in the video's content, ensuring reliability and relevance.

![RAG Pipeline](RAG%20Pipeline.png)

---

> A jupyter notebook demonstrate step by step guide how we have built the RAG pipeline.
> The main file is just the direct implementation which will be use to integrate for future Updates.

---

## Tech Stack

- Python
- LangChain
- FAISS
- HuggingFace
- Groq
- YouTube Transcript API
- dotenv
- uv

---

## What the Project Does

Chat Tube enables seamless interaction with YouTube videos through the following core functionalities:

- **Transcript Extraction**: Automatically fetches and processes transcripts from YouTube videos, removing timestamps to focus on textual content.
- **Question Answering**: Allows users to pose questions about the video, retrieving relevant context from the transcript and generating precise answers using AI.
- **Summarization**: Supports summarizing video content by querying for overviews or key points.
- **Interactive Mode**: Provides a command-line interface for multiple queries without reprocessing the video's data, making it efficient for repeated interactions.
- **Extensibility**: Designed for future integrations like web UIs (e.g., Streamlit) or browser extensions (e.g., Chrome plugins) to broaden accessibility.

---

## Final Product

The final product can be like anything which we can make

1. Chrome Plugin:

   - The user can install extension and directly plug it to the browser and interact with the video.

2. Streamlit UI:

   - We can make a user interface where user can paste the video url and we can interact with that video.

---

## Plan of Action

1. Youtube video to Transcript.

   - This can be done using document loader
   - we can also use youtube own api to fetch transcript.(This is the one which we are going to use)

2. Split the transcript into chunks.
3. convert them to embeddings.
   - Before converting join the strings part and remove the timings part from them
4. store them to vector store.
5. Create retriever
   - This will use to embedd query and perform semantic search in vector store and return related query.
6. Merge original and retrieved result to create a prompt.
7. Pass this prompt to LLM to generate response.
8. Final Chain to connect all components.

![Our Piple Line](image.png)

---

## Working Behind the Seens for Chain

Whatever data source we needed we first load that _(In our case it was youtube transcript which we load using youtube api and remove time stamp from it and store the text only)_ `-->` Splitted the data into chunks `-->` Convert the chunks to embeddings `-->` Store those embeddings in vector store `-->` Point the retriver to vector store with search type and number of documents need to retrieve i.e `k`

when invoke with query `-->` query goes to retriever `-->` retriever fetch the similar `k` number of document list from vector store `-->` these documents are formatted to single paragraph and become context `-->` Now the context and query are combined together to form a prompt `-->` then this prompt goes to llm `-->` llm get the context and query and give answer `-->` the answer is parsed through string output parser for easy to view.

---

## Setup and Installation

To get started with Chat Tube, follow these steps. We use `uv` for environment management, which provides fast and reliable Python package installation.

Clone the Repository

```bash
git clone https://github.com/anaskhaann/chat_tube.git
cd chat_tube
```

If `UV` is installed in the system then Run:

```bash
uv sync
```

OR

Create a venv and installed the required dependency manually after activating the venv.

```bash
# Create virtual env
python -m venv .venv

# Activate virtual env
.venv/Scripts/activate

pip install -r requirements.txt
```

Create a `.env` file in the project root with:

```bash
HUGGINGFACE_API_KEY=your_huggingface_key
GROQ_API_KEY=your_groq_key
```

Ensure the keys are valid and have access to the specified models.

Execute `python main.py` or `uv run main.py` in your terminal.

Enter questions interactively (e.g., "What is the main topic of the video?"). Type 'quit' to exit.

---

## Future Improvement

1. UI Based Enhancement
2. Evaluation
   - RAGas
   - Langsmith
3. Indexing
   - Document Ingestion(Preprocessing, translation etc)
   - Text Splitting(Better Techniques)
   - Better vector store
4. Retreivel
   1. Pre-Retrievel
      - Query Rewriting using llm
      - Multi query generation
      - Domain aware routing
   2. During-Retrievel
      - MMR
      - Hybrid Retrievel
      - Reranking
   3. Post-Retrievel
      - Contextual Compression
5. Augmentation
   - Prompt Template
   - Answer Grounding(Always give answer from context only)
   - Context window optimization
6. Generation
   - Answer with citation
   - Guard railing (Restrictions)
7. System Design
   - Multimodel
   - Agentic
   - Memory Based

---

Made with ❤️ By **Mohd Anas**
