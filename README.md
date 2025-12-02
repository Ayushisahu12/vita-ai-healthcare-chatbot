# 🩺 Vita AI – Personal Health Companion  
A lightweight AI-powered healthcare assistant built using **Python**, **Flask**, and simple **NLP** techniques.  
Vita AI helps users with:

- ✔ Symptom-based guidance  
- ✔ General wellness & lifestyle tips  
- ✔ Safe medication practices  
- ✔ Simple, structured, readable responses  
- ✔ Clean web interface (HTML + CSS)

> ⚠ **Disclaimer:** Vita AI provides general educational information only. It is **not a medical device** and does not replace professional diagnosis or treatment.

---

## 🚀 Features

### 🩹 Symptom Checker  
Detects common symptoms and provides basic guidance, red flags, and when to seek medical help.

### 🌿 Wellness & Lifestyle Tips  
Includes advice for:
- Sleep  
- Stress  
- Diet  
- Weight gain/loss  
- General healthy habits  

Structured into bullet points for clarity.

### 💊 Medication Safety  
General safety rules for:
- Self-medication  
- OTC drugs  
- Antibiotics  
- High-risk situations  

### 🖥 Clean & Modern UI  
- Responsive HTML/CSS interface  
- Chat-style interaction  
- Quick-action buttons  
- Privacy note automatically appended to each AI response  

---

## 🧠 Tech Stack

- **Python 3**
- **Flask**
- **Scikit-learn (TF-IDF for intent classification)**
- **NLTK**
- **HTML / CSS**
- **JSON-based training data**

---

## 📁 Project Structure

VitaAi/
│
├── app.py # Flask app
├── chatbot.py # Core chatbot logic
├── vita_nlu.py # Intent classification (TF-IDF)
├── symptom_checker.py # Symptom extraction & severity logic
├── data/
│ └── intents.json # Training data
├── templates/
│ └── index.html # Frontend UI
├── static/
│ └── style.css # Frontend styling
├── requirements.txt # Dependencies
└── README.md


## ▶️ How to Run Locally

### **1. Clone the repository**
```bash
git clone https://github.com/Ayushisahu12/vita-ai-healthcare-chatbot.git
cd vita-ai-healthcare-chatbot
2. Create a virtual environment
python -m venv venv
3. Activate it
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate

4. Install dependencies
pip install -r requirements.txt

5. Run the app
python app.py

6. Open in browser
http://127.0.0.1:5000

✨ Future Enhancements
Deploy online (Render / Railway)

Add user login system

Add ML model for better symptom classification

Chat history + storage

Voice input & TTS output

Screenshots
<img width="1594" height="761" alt="image" src="https://github.com/user-attachments/assets/014a66eb-9a4d-4401-b98d-201526f26d87" />


🤝 Contributing
Pull requests are welcome! For major changes, open an issue first.

📜 License
This project is open-source under the MIT License.

💙 Author
Ayushi Sahu
Feel free to ⭐ the repo if you find it useful!
