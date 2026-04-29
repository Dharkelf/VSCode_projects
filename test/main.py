print("Hello, World!")

# Langflow Requirements, Commands Collection

#Virtual Environment notes
# python3 -m venv .venv
# source .venv/bin/activate 
# deactivate
# which python
# cd /Users/office.t/VSCode_projects/test/ #ergänzen
# rm -rf venv

# Cmd Shift P - create Environment
# Cmd Shift G - Goto to Folder

# Update
# python3 -m pip install --upgrade pip
# python3 -m pip --version
# python3 -m pip install requests

# https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/

#Langflow
# pip install langflow -U
# https://docs.langflow.org/configuration-cli
# https://docs.langflow.org/get-started-installation
# langflow run

# Olama and ChromaDB
# pip install chromadb ollama
# pip UNinstall tiktoken unstructured - https://medium.com/h7w/how-to-build-local-ai-agents-with-python-ollama-langchain-chromadb-14b780a4eafb
# ollama pull mistral
# ollama run     MODEL
#
# https://www.youtube.com/watch?v=tVwdpQyjtOc
# ollama pull/rm llama3 (https://ollama.com/search?q=llama3) nomic-embed-text
# 
# 

# git rm -r --cached . 2>&1 | tail -3 && git add .gitignore test/main.py test/test.sh && git status --short
# git rm -r --cached --force . 2>&1 | tail -3
# git add .gitignore test/main.py test/test.sh && git status --short
# git commit -m "$(cat <<'EOF'
# git remote add origin https://github.com/Dharkelf/VSCode_projects.git
# git push -u origin main