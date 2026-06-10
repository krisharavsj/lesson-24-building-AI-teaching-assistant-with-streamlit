from groq1 import generate_response

import re
import streamlit as st

def looks_incomplete(text:str)->bool:
    if not text or len(text.strip())<10:
        return True
    t=text.strip()
    if t.endswith(("**","*","-","_",":",",","(","{","[")):
        return True
    if re.search(r"\d+\.\s*\*\$", t):
        return True
    if not re.search(r"[.!?]\s*$", t):
        return True
    return False

def complete_answer(question:str, max_rounds:int=2)->str:
    
    base_prompt=(
        "Answer clearly in numbered points"
        "Do not cut sentences. Finish each point fully.\n\n"
        f"Question:{question}"
    )

    ans=generate_response(base_prompt, temperature=0.3,max_tokens=1024)

    rounds=0
    while rounds<max_rounds and looks_incomplete(ans):
        cont_prompt=(
            "Continue EXACTLY from where you stopped"
            "do NOT repeat earlier text"
            "finish the incomplete points and complete the answer"
            f"Question:{question}\n\n"
            f"Answer so far:\n{ans}\n\nContinue:"
        )
        more=generate_response(cont_prompt,temperature=0.3,max_tokens=10)
        if not more or more.strip()in ans:
            break
        ans= (ans.rstrip() + "\n" + more.lstrip()).strip()
        rounds+=1
    return ans

def main():
    st.title("AI teaching assistant")
    st.write("Welcome! you can ask me any questions")
    
    user_input=st.text_input("Enter your question here: ")

    if user_input:
        st.write(f"**Your question:**{user_input}")
        response=complete_answer(user_input)
        st.write("**AI's answer: **")
        st.markdown(response)
    else:
        st.info("please enter a question to ask")

if __name__=="__main__":
    main()