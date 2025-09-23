import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama

# Ensure user is logged in
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("You are not logged in! Please login first.")
    st.stop()

st.title("Medico Q/A 💊")
st.write("Enter your symptoms, and I'll analyze them.")

# Initialize the model
llm = Ollama(model="gemma:2b")

# Define the prompt template
template = """
You are an AI doctor. A patient provides the following details:

- **Symptoms:** {symptoms}
- **Gender:** {gender}
- **Age:** {age}

Analyze the symptoms and provide:
1. **Possible Disease**
2. **How to Cure It**
3. **Precautions to Take**
4. **Recommended Medicines (if applicable)**
"""

prompt = PromptTemplate(input_variables=["symptoms", "gender", "age"], template=template)

# User Inputs
symptoms = st.text_input("Enter your symptoms:")
gender = st.selectbox("Select your gender:", ["Male", "Female", "Other"])
age = st.number_input("Enter your age:", min_value=1, max_value=120)

# Process input and generate response
if st.button("Analyze"):
    if symptoms:
        query = prompt.format(symptoms=symptoms, gender=gender, age=age)

        # Generate response using the LLM
        response = llm.invoke(query)

        st.subheader("Diagnosis & Treatment:")
        st.write(response)
    else:
        st.warning("Please enter your symptoms.")
