import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file,get_table_data
import streamlit as st
from src.mcqgenerator.MCQGenerator import generate_evaluate_chain
from src.mcqgenerator.logger import logging



# Loading json file
with open("/home/harry/Documents/Code/Data_Science/GenerativeAI/MCQ_Generator/Response.json",'r') as file:
    RESPONSE_JSON = json.load(file)

# Creating a title for the app

st.title("MCQs Creato Application with Langchain ")


# Create a form using st.form
with st.form('user_inputs'):
    
    #file Upload
    uploaded_file = st.file_uploader('Uplad a PDF or txt file')

    #Input Fiels 
    mcq_count = st.number_input("No of MCQs", min_value=3,max_value=50)

    # Subject 
    subject = st.text_input('Insert Subject',max_chars = 20)

    # Quiz Tone
    tone = st.text_input("Complexity Level of Questions",max_chars = 20,placeholder='simple')

    # Add Button
    button = st.form_submit_button("Create MCQs")

    #Check if the button is clicked and all fields have input

    if button and uploaded_file is not None and mcq_count and subject and tone:
        with st.spinner("Loading...."):
            try:
                text = read_file(uploaded_file)
                #Count tokens and the cost of API call
                response = generate_evaluate_chain(
                    {
                        "text":text,
                        "number":mcq_count,
                        "subject":subject,
                        "tone":tone,
                        "response_json":json.dumps(RESPONSE_JSON)
                    }
                )


            except Exception as e:
                traceback.print_exception(type(e),e,e.__traceback__)
                st.error("Error")

            else:
                #print(f"")
                if isinstance(response,dict):
                    # Extract the quiz data from the responses
                    quiz = response.get("quiz",None)
                    if quiz is not None:
                        table_data = get_table_data(quiz)
                        if table_data:
                            df = pd.DataFrame(table_data)
                            df.index= df.index+1
                            st.table(df)

                            # Display the review in a text box as well
                            st.text_area(label='Review',value=response['review'])
                        else:
                            st.error("Error in the table data")

                else:
                    st.write(response)





            
