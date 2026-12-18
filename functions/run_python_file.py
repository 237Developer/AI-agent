import os
import subprocess


def run_python_file(working_directory:str, file_path:str, args:list[str] | None = None)->str:
    try:  
        abs_wrk_dir=os.path.abspath(working_directory)
        abs_targert_dir=os.path.normpath(os.path.join(abs_wrk_dir, file_path))
        is_target_dir_wrk_dir=os.path.commonpath([abs_targert_dir, abs_wrk_dir])==abs_wrk_dir
        if not is_target_dir_wrk_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_targert_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", abs_targert_dir]
        if args is not None:
            command.extend(args)

        result=subprocess.run(
            command, 
            cwd=abs_wrk_dir,
            capture_output=True,
            text=True,
            timeout=30
        )
        output=[]
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stderr and not result.stdout:
            output.append("No output produced")
        else:
            if result.stdout:
                output.append(f"STDOUT:{result.stdout}")
            if result.stderr:
                output.append(f"STDERR:{result.stderr}")

        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"




schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python (.py) file inside the working directory. Use this function when the user asks to run, execute or launch a Python script. Returns the script's standard output and errors.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory."
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional command-line arguments to pass to the Python script."
                }
            },
            "required": ["file_path"]
        }
    }
}
