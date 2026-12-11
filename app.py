# ============================================================
# ENTERPRISE MULTI-PDF RAG v2 (Auto-Generated Export)
# ============================================================

# 1. Fetch the notebook from Google Drive or save current Colab session to a file
from google.colab import ipybootstrap
import json
import os

# We will write the current in-memory notebook code to a physical file in '/content/'
# Since we cannot easily fetch the live unsaved session directly via python in some configurations, 
# we can copy the notebook if it's already saved in your Google Drive, or save a .py script version.

# Let's save the current code cells we've built as a python app script first
!colab-port-to-script = True

# Alternatively, let's pull the actual notebook file if we can find it
import glob
notebooks = glob.glob("/content/*.ipynb") + glob.glob("/content/drive/MyDrive/Colab Notebooks/*.ipynb")

# If no notebook file is found locally, we will export our key python cells so your code is fully saved
with open("app.py", "w") as f:
    f.write("# Enterprise Multi-PDF RAG Application\n")
    # Let's write the code we want to commit

# Add any file in /content/ to Git tracking
!git add *.py *.ipynb 2>/dev/null || git add .

# Commit and Push
!git commit -m "Add application files and code to repository"
!git push origin main

# 1. Fetch the notebook from Google Drive or save current Colab session to a file
from google.colab import ipybootstrap
import json
import os

# We will write the current in-memory notebook code to a physical file in '/content/'
# Since we cannot easily fetch the live unsaved session directly via python in some configurations, 
# we can copy the notebook if it's already saved in your Google Drive, or save a .py script version.

# Let's save the current code cells we've built as a python app script first
!colab-port-to-script = True

# Alternatively, let's pull the actual notebook file if we can find it
import glob
notebooks = glob.glob("/content/*.ipynb") + glob.glob("/content/drive/MyDrive/Colab Notebooks/*.ipynb")

# If no notebook file is found locally, we will export our key python cells so your code is fully saved
with open("app.py", "w") as f:
    f.write("# Enterprise Multi-PDF RAG Application\n")
    # Let's write the code we want to commit

# Add any file in /content/ to Git tracking
!git add *.py *.ipynb 2>/dev/null || git add .

# Commit and Push
!git commit -m "Add application files and code to repository"
!git push origin main

import os
from IPython import get_ipython

ip = get_ipython()
cells = ip.history_manager.get_range()

code_lines = []
for session, lineno, inline_code in cells:
    if not any(inline_code.startswith(prefix) for prefix in ['!', 'git ', 'GITHUB_', 'from google.colab import userdata']):
        code_lines.append(inline_code)

with open('app.py', 'w') as f:
    f.write('# ============================================================\n')
    f.write('# ENTERPRISE MULTI-PDF RAG v2 (Auto-Generated Export)\n')
    f.write('# ============================================================\n\n')
    f.write('\n\n'.join(code_lines))

print('Code successfully saved to app.py')

!git add app.py
!git commit -m 'Add clean python application file (app.py)'
!git push origin main
print('GitHub Repository successfully updated!')