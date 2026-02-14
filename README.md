# LangChain Experiments

This repository contains a collection of experiments and implementations using the LangChain framework to explore Large Language Models (LLMs), embeddings, and prompt engineering.

## Project Structure

The project is organized into several key modules:

### 1. ChatModel
Demonstrates integration with various LLM providers using LangChain's chat interfaces.
- **Close-Source**: 
    - `gemini.py`: Integration with Google Gemini (`gemini-2.5-flash`).
    - `groqmodel.py`: Integration with Groq for high-performance inference.
    - `openaimodel.py`: Integration with OpenAI's `gpt-4o`.
- **Open-Source**:
    - `huggingface.py`: Integration with Hugging Face models (e.g., `zephyr-7b-beta`) via `HuggingFaceEndpoint`.

### 2. EmbeddingModels
Focuses on using text embeddings for semantic tasks.
- `doc_similarity.py`: Calculates cosine similarity between documents and queries using Google Generative AI embeddings.
- `embedding_local.py`: Local embedding implementation.
- `gemini_docs.py` & `gemini_query.py`: Document processing and querying workflows using Gemini.

### 3. Prompt
Focuses on prompt management and user interaction.
- `prompt_template.py`: A Streamlit application that uses `PromptTemplate` to summarize research papers in various styles and lengths.

## Setup

1.  **Environment Variables**: Create a `.env` file in the root directory with your API keys:
    ```env
    GOOGLE_API_KEY=your_key_here
    OPENAI_API_KEY=your_key_here
    GROQ_API_KEY=your_key_here
    HUGGINGFACEHUB_API_TOKEN=your_key_here
    ```

2.  **Dependencies**: Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Running the Streamlit App**:
    ```bash
    streamlit run Prompt/prompt_template.py
    ```

## Technologies Used
- **LangChain**: For orchestration and model abstraction.
- **Google Generative AI**: For Gemini models and embeddings.
- **OpenAI / Groq / Hugging Face**: For various LLM backends.
- **Streamlit**: For interactive web interfaces.
- **Scikit-learn**: For cosine similarity calculations.
