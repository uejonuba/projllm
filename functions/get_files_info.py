import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path,directory))
    # Will be True or False
    valid_target_path = os.path.commonpath([abs_path, target_path]) == abs_path
    if not valid_target_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(target_path):
        return f'Error: "{directory}" is not a directory'
    result = ""
    for myfile in os.listdir(target_path):
            filefix = os.path.join(target_path,myfile)
            result += f"- {filefix.split('/')[-1]}: file_size={os.path.getsize(filefix)} bytes, is_dir={os.path.isdir(filefix)}\n"

    return result


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

    

    