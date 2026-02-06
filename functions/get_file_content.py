import os
from config import *
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path,file_path))
    # Will be True or False
    valid_target_path = os.path.commonpath([abs_path, target_path]) == abs_path
    if not valid_target_path:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_path):
        return f'Error: "{file_path}" does not exist'
    content = ""
    with open(target_path, "r") as f:
        content = f.read(MAX_CHARS)
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the content of a file. Truncates file if too long",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file and its name.",
            ),
        },
    ),
)