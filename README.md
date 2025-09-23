# RAG AI Chatbot

This is a Retrieval-Augmented Generation (RAG) chatbot app.  
It lets you upload PDF/TXT documents, or search live from the web, and answer your questions by combining document retrieval + large language model (LLM) responses.

---

## 🔗 Live Demo

The app is deployed and live here:  
👉 [https://ragaiml.streamlit.app/](https://ragaiml.streamlit.app/)

---

## 🖼️ Demo Screenshot

<img width="1919" height="973" alt="image" src="https://github.com/user-attachments/assets/8778d5e8-622f-46f8-8200-46de43ba2921" />

---

## ⚙️ Features

- 📄 Upload PDF or TXT documents for RAG-based question answering  
- 🌐 Web search fallback (DuckDuckGo via LangChain-community)  
- 🔍 Full-text embedding & vector search (FAISS + Sentence-Transformers)  
- ⚡ Uses **Groq** LLM for fast text generation  
- 🎨 Dark/light theme & font size customization  
- 💬 Chat history tracking  
- 💾 Persistence: FAISS index + metadata saved locally  

---

## 🧰 Technologies Used

| Component         | Purpose                                      |
|-------------------|----------------------------------------------|
| Streamlit         | Front-end UI                                 |
| Sentence-Transformers | Local embeddings model (`all-MiniLM-L6-v2`) |
| FAISS (CPU)       | Vector search of document chunks             |
| Groq API          | Large language model (generation)            |
| DuckDuckGo / LangChain-community / ddgs | Web search tool integration |

---

## 🚀 How to Run Locally

1. Clone the repo  
   ```bash
   git clone https://github.com/HemachandRavulapalli/RAG.git
   
   cd RAG


2. Create a virtual environment & install dependencies

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux / macOS  
   .venv\Scripts\activate      # Windows

   pip install -r requirements.txt
   ```

3. Create a `.env` file with your API key

   ```ini
   GROQ_API_KEY=your_real_groq_api_key_here
   ```

4. Run the app

   ```bash
   streamlit run app.py
   ```

---

## 🔐 Deployment on Streamlit Cloud

The live version (`https://ragaiml.streamlit.app/`) is hosted on **Streamlit Cloud**.
To replicate the deployment:

* Connect this GitHub repo
* Set `app.py` as the entry point
* Use `requirements.txt` for installing dependencies
* Add a secret via Streamlit Cloud **Settings → Secrets**:

  ```toml
  GROQ_API_KEY = "your_real_groq_api_key"
  ```

---

## 🤝 Contributing

If you’d like to contribute:

* Fork the repo
* Create a branch for your feature or bugfix
* Submit a pull request

---

Enjoy using the RAG AI Chatbot!
— Hemachand Ravulapalli
