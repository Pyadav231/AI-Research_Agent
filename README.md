# AI Research Agent 

An AI-powered research assistant that performs real-time internet research and generates structured reports using FastAPI, Groq LLM, and Tavily Search API.
The system can analyze online information, summarize insights, provide sources, and automatically generate downloadable PDF research reports.

---

## Features

*  **Real-Time Web Research** using Tavily Search API
*  **AI Analysis** using Groq LLM models
*  **Automatic PDF Report Generation**
*  **Source Citations** included in the output
*  **FastAPI Backend API**
*  **Simple Chat Interface** for user interaction
*  **High Performance AI Inference**

---

## How It Works

User enters a topic → System searches the internet → AI analyzes information → Research report generated → PDF saved.

```
User Input
   ↓
FastAPI API
   ↓
Tavily Web Search
   ↓
Groq LLM Analysis
   ↓
Research Report + Sources
   ↓
PDF Report Generation
```

---

## Tech Stack

* Python
* FastAPI
* Groq LLM
* Tavily Search API
* ReportLab (PDF generation)
* HTML / JavaScript (simple frontend)

---

## Project Structure

```
ai-research-agent
│
├── app
│   ├── main.py
│   ├── agent.py
│   ├── tools.py
│   ├── config.py
│   ├── pdf_generator.py
│
├── reports
├── index.html
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Pyadav231/ai-research-agent.git
cd ai-research-agent
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory.

```
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open API documentation:

```
http://127.0.0.1:8000/docs
```

---

## Example API Request

POST `/research`

```json
{
 "topic": "Future of Artificial Intelligence"
}
```

---

## Example Response

```json
{
 "topic": "Future of Artificial Intelligence",
 "report": "AI is rapidly transforming industries...",
 "sources": [
   "https://example.com/article1",
   "https://example.com/article2"
 ],
 "pdf_report": "reports/Future_of_Artificial_Intelligence.pdf"
}
```

---

## PDF Output

The generated research report will automatically be saved in the **reports/** folder.

Example:

```
reports/Future_of_Artificial_Intelligence.pdf
```

---

## Chat Interface

Open the frontend file:

```
index.html
```

Enter a research topic and the system will generate an AI research report.

---

## Future Improvements

* Multi-agent AI research system
* Vector database (RAG architecture)
* Advanced UI dashboard
* Automatic citation ranking
* Deployment with Docker & cloud platforms

---

## Use Cases

* AI research assistant
* Market research automation
* Academic research summaries
* Content generation support
* Knowledge exploration tools

---

## Author

Pawan Kumar Yadav

AI / Software Engineering Enthusiast

---

## If you found this project useful

Please consider giving it a **star on GitHub**.
