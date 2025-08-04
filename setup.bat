@echo off
echo Setting up AI Assistant...
echo.

echo 1. Installing Python dependencies...
pip install -r requirements.txt
echo.

echo 2. Creating environment file...
if not exist .env (
    copy .env.example .env
    echo Environment file created! Please edit .env and add your OpenAI API key.
) else (
    echo Environment file already exists.
)
echo.

echo 3. Setup complete!
echo.
echo Next steps:
echo 1. Edit .env file and add your OpenAI API key
echo 2. Run: streamlit run app.py
echo.
pause
