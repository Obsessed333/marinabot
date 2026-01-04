import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        
        if args != None:
            command.extend(args)

        completed_p = subprocess.run(command, cwd=absolute_path, capture_output = True,  text=True, timeout=30)

        output_string = ""

        if completed_p.returncode != 0:

            output_string += f"Process exited with code {completed_p.returncode}"

            return output_string
        
        elif not completed_p.stdout and not completed_p.stderr:
            output_string += "No output produced"

            return output_string
        
        else:
            if completed_p.stdout:
                output_string += f"STDOUT: {completed_p.stdout}"

            elif completed_p.stderr:
                output_string += f"STDERR: {completed_p.stderr}"

            return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)