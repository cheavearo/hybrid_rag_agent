def generate_response(prompt):
    'A mocking response function like-chatbot API call.'

    prompt_lower = prompt.lower()

    if any(word in prompt_lower for word in ["hello", "hi", "hey"]):
        return (

            "How can I help you today?"
        )

    elif "rag" in prompt_lower:
        return """
        **Retrieval-Augmented Generation (RAG)**

        RAG is an AI architecture that combines information retrieval
        with language generation.

        Its typical workflow:

        1. User submits a question.
        2. The system retrieves relevant documents.
        3. Retrieved context is provided to an LLM.
        4. The LLM generates a context-aware answer.

        **Key components:**
        - Document processing
        - Embeddings
        - Vector database
        - Retrieval
        - LLM generation
        """

    elif "python" in prompt_lower:
        return """
        **Python** is a general-purpose programming language widely
        used in AI, machine learning, automation, and data science.

        Popular libraries include:
        - NumPy
        - Pandas
        - Scikit-learn
        - PyTorch
        - LangChain
        """

    else:
        return f"""
        Thanks for your question!

        You asked:

        > {prompt}

        I'm currently running in **Demo Mode** without an external
        LLM connection.

        Once you integrate your local language model or RAG pipeline,
        I'll be able to generate intelligent, context-aware responses.
        """