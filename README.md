

# 📘 DSA Instructor Bot

An interactive **AI-powered Data Structures & Algorithms Instructor** built with **Streamlit** and **SambaNova LLMs**.

Ask any DSA question → get simple, beginner-friendly explanations.
Ask anything else → the bot roast-mode activates 😈

---

## 🚀 Features

✅ Chat-style UI (like ChatGPT)
✅ Remembers conversation history
✅ DSA-only teaching assistant
✅ Instant local web app
✅ Free + lightweight
✅ Powered by SambaNova Llama 70B

---

## 🛠 Tech Stack

* **Frontend/UI:** Streamlit
* **LLM API:** SambaNova Systems
* **Language:** Python
* **Environment:** python-dotenv

---

## 📂 Project Structure

```
DSA_Instructor/
│
├── app.py          # Streamlit UI app
├── .env            # API key (not committed)
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone repo

```bash
git clone https://github.com/<your-username>/dsa-instructor.git
cd dsa-instructor
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

OR

```bash
pip install streamlit sambanova python-dotenv
```

---

### 3️⃣ Add API key

Create `.env` file:

```
SAMBANOVA_API_KEY=your_api_key_here
```

Get your key from SambaNova dashboard.

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

Open browser:

```
http://localhost:8501
```

---

## 💬 Usage

### Example inputs

```
Explain binary search
What is time complexity of merge sort
Implement stack using array
```

### Non-DSA example

```
Who is president of USA
```

Bot will respond rudely as designed 😂

---

## 🎯 Screenshots

### Chat Interface

Clean conversational UI with history and instant responses.

---

## 🔥 Customization

### Change model

Inside `app.py`:

```python
MODEL = "Llama-3.3-Swallow-70B-Instruct-v0.4"
```

---

### Modify instructor behavior

Edit:

```python
SYSTEM_PROMPT = """..."""
```

---

## 🚀 Deployment (optional)

You can deploy free on:

* Streamlit Cloud
* Render
* Railway

---

## 📌 Future Improvements

* [ ] Streaming responses
* [ ] Dark mode
* [ ] Model switcher
* [ ] Save chat history
* [ ] Deploy online
* [ ] Voice input

---

## 🧠 Use Cases

* DSA practice
* Interview prep
* Quick explanations
* Student learning tool
* Mini AI tutor project

---

## 👨‍💻 Author

**Rohit Kumar**

Built as a learning + AI experimentation project.

---

## ⭐ If you like it

Give the repo a star 🌟
Helps a lot!
