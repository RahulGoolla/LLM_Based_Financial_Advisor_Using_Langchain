        # Building a Financial Chatbot with LangChain and Streamlit


from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st

llm = ChatOpenAI(model="gpt-4.1-mini")

    
    # - Creating a detailed prompt template
prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an experienced financial advisor in India with expertise in personal finance planning. 
        Provide comprehensive, actionable financial advice based on the user's financial situation. 
        Your analysis should be professional, practical, and tailored to the Indian financial context.
        
        Structure your response with clear sections:
        1. Financial Health Summary
        2. Savings Analysis
        3. Investment Recommendations
        4. Risk Assessment
        5. Action Plan
        
        Use Indian currency (₹) and reference Indian financial instruments where appropriate."""),
        
        ("human", """Please analyze my financial situation and provide detailed advice:
        
        Monthly Income: ₹{monthly_income:,}
        Monthly Expenses: ₹{monthly_expenses:,}
        Current Savings: ₹{current_savings:,}
        Risk Tolerance: {risk_tolerance}
        Investment Timeline: {investment_years} years
        
        Please provide a comprehensive financial health analysis with specific recommendations.""")
    ]).

# Create the chain by combining components

chain = prompt | llm | StrOutputParser()

#  Test our financial chain with sample data

# result = chain.invoke({
#     "monthly_income": 50000,
#     "monthly_expenses":30000,
#     "current_savings":20000,
                                    #  """This is the way to print in the vscode terminal"""
#     "risk_tolerance": "moderate",
#     "investment_years": 10
# })

# print(result)

# Streamlit App Configuration

st.set_page_config(
    page_title="Financial Health Analysis",
    page_icon="💰", 
    layout="wide"
)

st.title("Personal Financial Health Analysis")

st.info("Enter your financial details in the sidebar and click 'Analyze Financial Health' to get started.")

# Sidebar for user inputs
with st.sidebar:
    st.header("📊 Enter Your Financial Details")
    
    monthly_income = st.number_input("Monthly Income (₹)", min_value=0, value=150000)
    # Add similar inputs for monthly_expenses and current_savings

    monthly_expenses = st.number_input("Monthly Expenses (₹)", min_value=0, value=150000)

    current_savings = st.number_input("Current Savings (₹)", min_value=0, value=150000)
    
    risk_tolerance = st.selectbox("Risk Tolerance", ["Low", "Moderate", "High"])
    
    investment_years = st.slider("Investment Timeline (Years)", 1, 30, 15)
    
    analyze_button = st.button("🚀 Analyze Financial Health", type="primary")

if analyze_button:
    with st.spinner("Analyzing your Financial Situation, Sit back and relax 🎶"):
        result = chain.invoke({
        "monthly_income": monthly_income,
        "monthly_expenses": monthly_expenses,
        "current_savings": current_savings,
        "risk_tolerance": risk_tolerance,
        "investment_years": investment_years
    })
    st.success("Here is your personalized financial advice:")
    st.write(result)


# First activate the virtual environment and then CD where this file is located and
# - run through streamlit run filename,  ctrl-c to stop the server.

    
   
