import os
from config import *
from google.genai import types

def get_file_content(working_directory, file_path):
  abs_working_dir = os.path.abspath(working_directory)
  target_file_path = os.path.abspath(os.path.join(working_directory, file_path))
  if not target_file_path.startswith(abs_working_dir):
    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
  
  if not os.path.isfile(target_file_path):
    return f'Error: File not found or is not a regular file: "{file_path}"'
  
  try:
    with open(target_file_path, "r") as f:
      file_content_string = f.read(MAX_CHARS)

      if len(file_content_string) == MAX_CHARS:
        file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
      return file_content_string
  except Exception as e:
    return f"Error reading file: {e}"
  
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the file content in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path relative to the working directory.",
            ),
        },
    ),
)
  