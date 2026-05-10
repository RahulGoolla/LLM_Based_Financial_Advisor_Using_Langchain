# 💰 AI Financial Advisor Chatbot

An intelligent Financial Advisor Chatbot built using **LangChain + OpenAI + Streamlit + Python** that helps users analyze their financial health and receive personalized investment guidance based on their income, expenses, savings, and risk tolerance.

This project simulates an experienced financial advisor focused on the ***Indian financial context***, providing practical and actionable financial suggestions.

---

## 🚀 What This Project Does

The chatbot asks users for:

- Monthly Income
- Monthly Expenses
- Current Savings
- Risk Tolerance (Low / Moderate / High)
- Investment Timeline

Using these inputs, it generates:

✔ Financial Health Summary  
✔ Savings Analysis  
✔ Investment Recommendations  
✔ Risk Assessment  
✔ Personalized Action Plan

The goal is to make financial planning simple, accessible, and AI-driven.

---

## 🛠 Tech Stack

### Backend
- Python

### AI Layer
- LangChain
- OpenAI API (GPT-4.1 Mini)

### Frontend
- Streamlit

### Environment Management
- python-dotenv

---

## ⚙ How It Works

The project uses:

### `ChatOpenAI()`
To connect with OpenAI’s language model for generating financial advice.

### `ChatPromptTemplate()`
To create structured prompts that guide the LLM like a professional Indian financial advisor.

### `StrOutputParser()`
To convert model responses into clean readable output.

### Streamlit
To provide an interactive UI where users can enter financial details and get instant analysis.

---

## 📌 Example Use Case

Suppose a user enters:

- Income → ₹50,000/month
- Expenses → ₹30,000/month
- Savings → ₹20,000
- Risk Tolerance → Moderate
- Investment Timeline → 10 Years

The chatbot will provide personalized advice such as:

- emergency fund planning
- SIP recommendations
- mutual fund suggestions
- tax-saving options
- risk-balanced investment strategies

---

## ▶ How to Run

### Step 1: Clone Repository

```bash
git clone https://github.com/RahulGoolla/LLM_Based_Financial_Advisor_Using_Langchain.git
cd LLM_Based_Financial_Advisor_Using_Langchain
```
### Step 2: Install Required Packages
```bash
pip install -r requirements.txt
```
### Step 3: Create .env File
```bash
OPENAI_API_KEY=your_api_key_here
```
### Step 4: Run Streamlit App
```bash
streamlit run financialadvisor_chatbotusingchain.py
```
This will open the Streamlit web application in your browser where users can enter their financial details and receive personalized financial advice powered by AI.

🔮 Future Improvements

This project can be extended further with advanced and real-world features such as:

Financial dashboard with charts and spending insights
Expense tracking and monthly budgeting system
Downloadable PDF financial reports
Goal-based investment planning
Retirement planning assistant
Voice-enabled AI financial assistant
Smart tax-saving recommendations
Personalized SIP and mutual fund suggestions
Portfolio risk analysis

These features can make the chatbot more powerful and closer to a real-world intelligent financial assistant.




