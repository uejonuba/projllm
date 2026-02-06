import os
from config import *
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path,file_path))
    # Will be True or False
    valid_target_path = os.path.commonpath([abs_path, target_path]) == abs_path
    if not valid_target_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(abs_path, exist_ok=True)
    with open(target_path, "w") as f:
        f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates a file at the specified file path and with the provided content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        #required=["file_path","content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to be written to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content for the file that is to be created.",
            ),
        },
    ),
)
