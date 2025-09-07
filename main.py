from dotenv import load_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough,
)
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from youtube_transcript_api import TranscriptsDisabled, YouTubeTranscriptApi

load_dotenv()


"""First we need to load data which is youtube video transcript"""
yt_transcript = YouTubeTranscriptApi()

video_id = "Gfr50f6ZBvo"


# Create function to get tanscript
def get_transcript(video_id_from_url):
    try:
        transcript_list = yt_transcript.fetch(
            video_id=video_id_from_url, languages=["en"]
        )

        # This part is getting only text from transcript and not time stamp
        return " ".join(chunk.text for chunk in transcript_list)

    except TranscriptsDisabled:
        print("No captions available for this video.")


transcript = get_transcript(video_id)

"""Split the transcript into chunks for easier embedding and retrievel task"""

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.create_documents([transcript])


"""Store it to the vector store FAISS"""

# Using Qwen from HuggingFace for Embedding Purpose
embedding_model_url = "Qwen/Qwen3-Embedding-8B"

embeddings = HuggingFaceEndpointEmbeddings(model=embedding_model_url)

# Storing EMbeddings in FIASS
vector_store = FAISS.from_documents(chunks, embeddings)


"""Now our embeddings are stored create a retriever which will retrieve similar documents from the vector storage"""

# create basic similary retrieval with top 3 documents to fetch
retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})


# We need to create a function which will join all strings of the retrieved documents and make it one paragraph
def context_text_convertor(retrieved_docs):
    context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
    return context_text


"""Create Prompt using user query and retrieved context"""

# create Chat model using Groq
text_model_url = "openai/gpt-oss-20b"
llm = ChatGroq(model=text_model_url)

# create a prompt template to join context and user query
prompt = PromptTemplate(
    template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}
    """,
    input_variables=["context", "question"],
)


"""Final Chains for all components together"""

# Parallel chain --> To get context and query for prompt generation
my_parallel_chain = RunnableParallel(
    {
        "context": retriever | RunnableLambda(context_text_convertor),
        # We need question as it is to make final prompt with context
        "question": RunnablePassthrough(),
    }
)

# Output Parser
parser = StrOutputParser()

# our prompt expect two inputs, context and a question which we are getting from parallel chain
final_chain = my_parallel_chain | prompt | llm | parser

# Interactive Loop for Multiple Questions:
while True:
    question = input("Enter your question (or 'quit' to exit): ").strip()
    if question.lower() == "quit":
        break
    if question:
        result = final_chain.invoke(question)
        print(f"Answer: {result}")
    else:
        print("Please enter a valid question.")
