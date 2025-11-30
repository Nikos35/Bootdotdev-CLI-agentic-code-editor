import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):

    try:

        full_path = os.path.join(working_directory, file_path) # if the directory is outside the working directory, this will return the directory (correctly)
        abs_path = os.path.abspath(full_path)

        if not abs_path.startswith(os.path.abspath(working_directory)):
             return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File "{file_path}" not found'
        if not file_path.endswith("py"):
             return f'Error: "{file_path}" is not a Python file.'
        
        if args != []:
            args = list(args.split(" "))


        sub_proc = subprocess.run(['python', abs_path] + args, timeout=30, capture_output=True, check=True, text=True)


        return_string = f'STDOUT: {sub_proc.stdout if sub_proc.stdout != '' else 'No output produced'}\nSTDERR: {sub_proc.stderr if sub_proc.stderr != '' else 'No output error produced'}'

        if sub_proc.returncode != 0:
            return_string += f' Process exited with code {sub_proc.returncode}'

        return return_string


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python (.py) file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the specified file relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="(optional) Arguments to run the file with. Seperate each argument with a single space",
            ),
        },
    ),
)