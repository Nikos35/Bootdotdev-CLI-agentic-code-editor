import os
from config import MAX_CHARS
from google.genai import types
 
def get_file_content(working_directory, file_path):
    try:

        full_path = os.path.join(working_directory, file_path) # if the directory is outside the working directory, this will return the directory (correctly)
        abs_path = os.path.abspath(full_path)

        if not abs_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        


        with open(full_path) as file:
            file_content_string = file.read(MAX_CHARS + 1)

            if len(file_content_string) > MAX_CHARS:
                file_content_string = file_content_string[:MAX_CHARS] + f'[...File "{file_path}" truncated at 10000 characters]'

        return file_content_string

    except Exception as e:
        return f'Error: getting file contents: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Gets the content of the specified file truncated to {MAX_CHARS}, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the specified file relative to the working directory",
            ),
        },
    ),
)