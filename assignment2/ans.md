1.Where would you rate yourself on (LLM, Deep Learning, AI, ML). A, B, C [A = can code independently; B = can code under supervision; C = have little or no understanding]

Ans -- I rate myself B. although i can code independently but all i do have is project knowledge and i do not have any industry experience.


2.What are the key architectural components to create a chatbot based on LLM? Please explain the approach on a high-level

ans -- user interface -> backend API -> prompt construction , memory , Rag ->vector database | Conversation Memory(sql , nosql) ->LLM -> validation , guardrails , formatting -> final output

this is the hld design . and for scaling and to make it cost efficient we might have to do some changes according to the needs.

3.Please explain vector databases. If you were to select a vector database for a hypothetical problem (you may define the problem) which one will you choose, and why?

Ans -- A vector database is a specialised database to store embeddings (high dimensional numerical values ) 
we can search by semantic meanings using vector database unlike traditional databases which does by exact word matching.

I would choose Qdrant because it offers fast searches, metadata filtering, and good scalability. I would use it to store document embeddings, retrieve relevant information based on user questions, and pass that information to the LLM through a RAG pipeline to generate meaningful answers.