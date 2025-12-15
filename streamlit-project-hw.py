from google import genai
from google.genai import types
import streamlit as st
import config_streamlit_hw_1

client = genai.Client(api_key=config_streamlit_hw_1.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
def st_setup():    
    st.title("Welcome to AN AI HELPER")
    if "conversation" not in st.session_state:
        st.session_state.conversation = []
    st.write("ASk any question you want to gemini")
    roles = ['Scientist', 'Teacher', 'Friend', 'Parents']
    selected_option = st.selectbox("What would you want the gemini to give answer as?", roles)
    user_input = st.text_input("Enter you question here:")
    if selected_option:
        prompt = f"You are a {selected_option}.Explain \n{user_input}"
    if st.button("Ask"):
        response = generate_response(prompt)    
        st.write(f"{response}")
        st.session_state.conversation.append({"question":user_input, "answer":response})
    
    if st.button("Clear Convo"):
        st.session_state.conversation = []
        st.success("Done")
        
    elif st.button("Display Convo"):
        for i, chat in enumerate(st.session_state.conversation):
            st.markdown(f"**You** *{chat['question']}*")
            st.markdown(f"**AI** : *{chat['answer']}*")
            
            
        
def main():
    st_setup()
if __name__ == "__main__":
     main()    

