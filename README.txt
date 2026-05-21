RUN COMMANDS

1.
py -m venv .venv

2.
.venv\Scripts\activate

3.
pip install -r requirements.txt

4.
Set your Anthropic API key as an environment variable:

  Windows (Command Prompt):
    set ANTHROPIC_API_KEY=your_api_key_here

  Windows (PowerShell):
    $env:ANTHROPIC_API_KEY="your_api_key_here"

  Mac / Linux:
    export ANTHROPIC_API_KEY=your_api_key_here

  Get your key at: https://console.anthropic.com/

5.
uvicorn app:app --reload

6.
Right click DocuChat_AI.html

7.
Open with Live Server