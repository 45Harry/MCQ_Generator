import os
import PyPDF2
import json
import traceback

def read_file(file):
    if file.name.endswith('.pdf'):
        try:
            pdf_reader=PyPDF2.PdfReader(file)
            text=''
            for i in range(len(pdf_reader.pages)):
                text+=pdf_reader.pages[i].extract_text()

            return text
        except Exception as e:
            raise Exception("Error reading the PDF file")


    elif file.name.endswith('.txt'):
        return file.read().decode('utf-8')
    
    else:
        raise Exception(
            'Unsupported file format only pdf and text file supported'
        )
    

import json
import traceback

def get_table_data(quiz_str):
    try:
        # Handle empty string or None
        if not quiz_str or not quiz_str.strip():
            print("[Error] Empty or invalid quiz string.")
            return False

        # Convert the quiz from a str to dict
        quiz_dict = json.loads(quiz_str)
        quiz_table_data = []

        # Iterate over the quiz dictionary and extract the required information
        for key, value in quiz_dict.items():
            mcq = value['mcq']
            options = ' || '.join(
                [f'{option} -> {option_value}' for option, option_value in value['options'].items()]
            )
            correct = value['correct']
            quiz_table_data.append({'MCQ': mcq, "Choices": options, 'Correct': correct})
        return quiz_table_data

    except Exception as e:
        print("[Error] Failed to process quiz data:")
        traceback.print_exception(type(e), e, e.__traceback__)
        return False

