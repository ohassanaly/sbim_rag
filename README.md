# SBIM RAG

This project aims at offering a RAG system on **Randomized Clinical Trial (RCT) protocols** from [URC Saint Louis](https://recherche-hopitauxnord-u-pariscite.aphp.fr/unite-de-recherche-clinique-lariboisiere-saint-louis-urc/)

Currently the architecture is based on an intelligent agent then handles user queries by deciding when to retrieve information, evaluate document relevance, and generate accurate responses.

![Project overview](assets/architecture.png)

---

## Technical stack
LangChain  
LangGraph  
Langsmith  
ChromaDB  
OpenAI

## Database

- **40 protocols available**  
- The collection will continue to grow over time