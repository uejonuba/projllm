import os
import subprocess
from config import *
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path,file_path))
    # Will be True or False
    valid_target_path = os.path.commonpath([abs_path, target_path]) == abs_path
    if not valid_target_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not (os.path.isfile(target_path) and os.path.exists(target_path)):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_path]
    if args != None: 
        command.extend(args)
    
    myprocess = subprocess.run(command, timeout=30, text=True, capture_output=True)
    myoutput = ""
    if myprocess.returncode != 0 :
        myoutput+=f"Process excited with code {myprocess.returncode}\n"
    if (myprocess.stdout == None) and (myprocess.stderr == None):
        myoutput+=f"No output produced\n"
    if (myprocess.stdout != None):
        myoutput += f"STDOUT:{myprocess.stdout}\n"
    if (myprocess.stderr != None):
        myoutput += f"STDERR:{myprocess.stderr}\n"
    
    return myoutput

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file when given the filepath",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required = ["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filename of the file to be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional arguments for the code to be run",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument to pass to the Python file",
)
            ),      
        },
    ),
)