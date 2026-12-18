import os
from config import character_limit

def get_file_content(working_directory:str, file_path:str)->str:
    try:
        abs_working_dir=os.path.abspath(working_directory)
        target_dir=os.path.normpath(os.path.join(abs_working_dir, file_path))
        is_file_path_in_working_dir=os.path.commonpath([abs_working_dir,target_dir])==abs_working_dir

        if not is_file_path_in_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        #read file content 
        with open(target_dir) as f:
            contents=f.read(character_limit)
            if f.read(1):
                contents +=f'[...File "{file_path}" truncated at {character_limit} characters]'
            return contents
    except Exception as e:
        return f"Error: {e}"
        
schema_get_file_content={
    "type":"function",
    "function":{
        "name":"get_file_content",
        "description":"Read the content of a specified file inside the working directory. The content is truncated if it exceeds the character limits.",
        "parameters":{
            "type":"object",
            "properties":{
                "file_path":{
                    "type":"string",
                    "description":"Path to the file to read, relative to the working directory."
                }
            },
            "required":["file_path"],
        }
    }
}