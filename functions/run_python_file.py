import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
  abs_working_dir = os.path.abspath(working_directory)
  target_file_path = os.path.abspath(os.path.join(working_directory, file_path))
  if not target_file_path.startswith(abs_working_dir):
    return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
  
  if not os.path.exists(target_file_path):
    return f'Error: File "{file_path}" not found.'
  
  if not file_path.endswith(".py"):
    return f'Error: "{file_path}" is not a Python file.'

  try:
    command = ["python", target_file_path] + args
    result = subprocess.run(command, timeout=30, capture_output=True, text=True, cwd=abs_working_dir)
    execution = f"STDOUT: {result.stdout}\n"
    execution += f"STDERR: {result.stderr}\n"
    
    if result.returncode != 0:
      execution += f"Process exited with code {result.returncode}\n"
    
    if not result.stdout:
      execution += f"No output produced."
    
    return execution

  except Exception as e:
    f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
  name="run_python_file",
  description="Run a python file, constrained to the working directory.",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "file_path": types.Schema(
        type=types.Type.STRING,
        description="The file path relative to the working directory.",
      ),
      "args": types.Schema(
        type=types.Type.ARRAY,
        description="The list of arguments to run with the file.",
        items=types.Schema(type=types.Type.STRING),
      ),
    },
  ),
)
