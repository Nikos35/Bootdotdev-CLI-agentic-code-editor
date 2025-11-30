import os
from google.genai import types

def write_file(working_directory, file_path, content):
    print(f'running! {file_path}, {content}')
    try:

        full_path = os.path.join(working_directory, file_path) # if the directory is outside the working directory, this will return the directory (correctly)
        abs_path = os.path.abspath(full_path)

        if not abs_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        with open(full_path, mode='w') as file:
            file.write(content)

        with open(full_path) as f:
            cont = f.read()
            
            if cont == content:
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: getting file contents: {e}'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the file with the content provided, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content with which to overwright the file",
            ),
        },
    ),
)