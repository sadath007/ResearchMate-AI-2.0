:::writing{variant="document" id="62841"}

🚀 \*\*Live Demo:\*\* https://researchmate-ai-20-5qn96vgleuzqoojdkgn67s.streamlit.app/

\# ResearchMate AI 2.0



An AI-powered research assistant built with Python and Streamlit. ResearchMate AI helps users explore research topics, search the web, process academic PDFs, and ask questions about research papers using Retrieval-Augmented Generation (RAG).



\## Features



\- \*\*AI Research Assistant:\*\* Explore research topics and retrieve relevant web search results.

\- \*\*PDF Upload and Processing:\*\* Upload academic papers and extract their text.

\- \*\*RAG-Based Question Answering:\*\* Ask questions about uploaded PDFs using FAISS vector search.

\- \*\*Academic Responses:\*\* Generate structured, document-grounded answers with page references.

\- \*\*LLM Integration:\*\* Uses Groq for AI-powered responses.



\## Technologies Used



\- Python

\- Streamlit

\- Groq API

\- LangChain

\- Hugging Face Sentence Transformers

\- FAISS

\- PyPDF

\- DuckDuckGo Search



\## Project Structure



```text

ResearchMate-AI-2.0/

├── app.py

├── requirements.txt

├── README.md

├── .gitignore

├── researchmate/

│   ├── \_\_init\_\_.py

│   ├── llm.py

│   ├── web\_search.py

│   ├── researcher.py

│   ├── pdf\_processor.py

│   └── rag\_pipeline.py

└── test\_search.py

```



\## Installation



Clone the repository:



```bash

git clone https://github.com/sadath007/ResearchMate-AI-2.0.git

cd ResearchMate-AI-2.0

```



Create and activate a virtual environment:



```powershell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

```



Install the required dependencies:



```bash

pip install -r requirements.txt

```



\## API Configuration



Create a `.env` file in the root directory and add your Groq API key:



```env

GROQ\_API\_KEY=your\_groq\_api\_key\_here

```



Replace the placeholder with your own key. Never upload `.env` to GitHub.



\## Run the Application



```bash

python -m streamlit run app.py

```



Open the local URL displayed in your terminal, usually:



http://localhost:8501



\## How to Use



1\. Launch ResearchMate AI.

2\. Open the AI Research section to explore a research topic.

3\. Upload a research paper in the PDF Assistant section.

4\. Process the PDF.

5\. Ask questions about the uploaded paper.

6\. Review the AI-generated answers and available page references.



\## Security



\- API credentials are stored in environment variables.

\- `.env` and `.venv` are excluded using `.gitignore`.

\- Uploaded research PDFs are excluded from Git tracking.



\## Author



\*\*Sadath Fatima\*\*



GitHub: https://github.com/sadath007

:::

