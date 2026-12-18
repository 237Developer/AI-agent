import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_wrk_dir=os.path.normpath(os.path.abspath(working_directory))
        target_dir=os.path.normpath(os.path.join(abs_wrk_dir, file_path))
        is_target_dir_in_working_dir=os.path.commonpath([abs_wrk_dir, target_dir])==abs_wrk_dir

        if not is_target_dir_in_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error:{e}"
    

schema_write_file= {
        "type":"function",
        "function":{
            "name":"write_file",
            "description":"write in a file in a specified directory, relative to the relative to the working directory",
            "parameters":{
                "type":"object",
                "properties":{
                    "file_path":{
                        "type":"string",
                        "description":"the path of the file to write.",
                    },
                    "content":{
                        "type":"string",
                        "description":"the content to write into the file."
                    }
                },
                "required":["file_path","content"]
            }
        }
    }