# StreamlitDay1

The Awesome Number Generator displays a random integer from 1 to 10. Click **Generate a random number 1-10** to draw again. The same number can appear twice in a row.

## Run on Windows

The app was tested with Python 3.14.7 and Streamlit 1.68.0. From the project folder in PowerShell, create a virtual environment and install the versions recorded in `requirements.txt`.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the app with this command each time you want to use it.

```powershell
.\.venv\Scripts\python.exe -m streamlit run main.py
```

Open the local URL shown in the terminal if your browser does not open automatically. Press Ctrl+C in the terminal to stop the app.

In PyCharm, select `.venv\Scripts\python.exe` inside this project as the interpreter.
