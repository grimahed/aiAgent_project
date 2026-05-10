import os
import subprocess

def run_python_file(working_directory, file_path, args=None):

    working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.normpath(os.path.join(working_directory, file_path))
    valid_target_dir = os.path.commonpath([working_directory, abs_file_path]) == working_directory

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", abs_file_path]
    if args:
        command.extend(args)
    try:
        
        process = subprocess.run(command, text=True, capture_output=True, cwd=working_directory, timeout=30)
        out_string = ""
        if process.returncode != 0:
            out_string += f"Process exited with code {process.returncode}\n"
        if process.stdout == "" and process.stderr == "":
            out_string += "No output produced"
        else:
            out_string += f"STDOUT: {process.stdout}\n" +  f"STDERR: {process.stderr}"
        return out_string
    except Exception as e:
        return f'Error: executing Python file: {e}'
