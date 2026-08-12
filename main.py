import os
from google import genai

client = genai.Client(api_key=os.getenv("api_key"))

# Gathering the project context
def collect_project_context(root="."):
    context = ""
    for dirpath, _, filenames in os.walk(root):
        # skip service folders -_-
        if any(part.startswith(".") or part in ("venv", "__pycache__", "node_modules")
               for part in dirpath.split(os.sep)):
            continue
        for name in filenames:
            if name.endswith((".py", ".js", ".ts", ".json", ".toml", ".cfg")):
                path = os.path.join(dirpath, name)
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        content = f.read()
                    context += f"\n\n### file: {path}\n```\n{content}\n```"
                except Exception:
                    pass
    return context

project_context = collect_project_context(".")

prompt = f"""You are a README.md file generator.
Analyze the project code below and create a detailed README.md file in English:
- Project name and brief description
- Installation instructions
- Usage examples
- Project structure

Project code:
{project_context}
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)


with open("README.md", "w", encoding="utf-8") as f:
    f.write(response.text)

print("README.md successfully created!")