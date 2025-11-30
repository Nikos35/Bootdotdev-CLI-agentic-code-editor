import os
from google.genai import types


def get_files_info(working_directory, directory="."):

    try:
        full_path = os.path.join(working_directory, directory) # if the directory is outside the working directory, this will return the directory (correctly)
        abs_path = os.path.abspath(full_path)

        if not abs_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        
        
        # check if the abs path of "full_path" even exists with isdir or isfile, if it does it should be within the working directory because if it wasn't within the working dir than the path wouldn't exist and isdir or isfile would return false


        # turns out full path will not join working directory with an existing ABSOLUTE directory that is outside the scope of working_directory
        # path.abs_path is horse shit because it will just add the abs path of the project to whatever you pass into it

        dir_list = os.listdir(full_path)

        built_string = f"Result for '{directory}' directory \n"

        for f in dir_list:
            is_dir = os.path.isdir(os.path.join(full_path, f))
            size = os.path.getsize(os.path.join(full_path, f))
            built_string += f" - {f}: file_size={size} bytes, is_dir={is_dir}\n"
        
        return built_string
    except Exception as e:
        return f"Error listing files info: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)