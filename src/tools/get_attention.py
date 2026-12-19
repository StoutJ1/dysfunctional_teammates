import os
import subprocess
import requests
import chime
def get_user_input_tool_schema():
    schema_curl_tool = { 
    "type": "function",
        "name": "get_user_input",
        "description": "Download page to shared_space/pages folder",
        "parameters": {
            "type": "object",
            "properties": {
                "question_or_comment": {
                    "type": "string",
                    "description": "Question or comment for user"
                },
            
                    
            }
        },
        "required": ["question_or_comment"],
    "strict": True}

    return schema_curl_tool

def get_user_input(working_directory,question_or_comment):
    print("Attention Requested")
    chime.success()
    output_string = input("Question_Comment"+question_or_comment)
    return(output_string)