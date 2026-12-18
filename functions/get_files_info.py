import os


def get_files_info(working_directory:str, directory:str=".")->str:
    try:
        abs_working_directory=os.path.abspath(working_directory)
        target_dir=os.path.normpath(os.path.join(abs_working_directory, directory))
        is_target_dir_in_working_dir=os.path.commonpath([abs_working_directory, target_dir])==abs_working_directory

        if not is_target_dir_in_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        is_target_dir_a_dir=os.path.isdir(target_dir)

        if not is_target_dir_a_dir:
            return f'Error: "{directory}" is not a directory'
    
        target_dir_content = sorted(os.listdir(target_dir))

        content_list = []

        for c in target_dir_content:
            c_name = c
            path_to_content = os.path.join(target_dir, c_name)
            c_size = os.path.getsize(path_to_content)
            is_c_a_dir = os.path.isdir(path_to_content)
            c_str = f"  - {c_name}: file_size={c_size} bytes, is_dir={is_c_a_dir}"
            content_list.append(c_str)
        content_str = "\n".join(content_list)
        dir_name = "current" if directory == "." else f"'{directory}'"
        return f"Result for {dir_name} directory:\n{content_str}"
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}