# dependency-inspect

An open-source package health auditor tool built on top of the public npm Registry API. It aggregates dependency trees, release trajectories, and maintainer information instantly so that developers don't have to navigate structural dependencies manually.

## How to run on a machine for first time

### Prerequisites
Ensure you have **Python 3.8+** installed on your workstation.

### Step-by-Step Launch Commands
Execute these commands cleanly inside your terminal root directory:

```bash
# 1. Create a isolated virtual environment
python -m venv .venv

# 2. Activate the environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows Command Prompt:
.venv\Scripts\activate

# 3. Securely install required dependencies
pip install -r requirements.txt

# 4. Spin up the application server
python app.py

```

Open your browser and navigate directly to: 
```bash
http://127.0.0.1:5000
```