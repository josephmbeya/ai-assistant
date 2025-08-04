@echo off
echo 🚀 AI Assistant Deployment Helper
echo.

echo Checking if Git is initialized...
if not exist .git (
    echo Initializing Git repository...
    git init
    git add .
    git commit -m "Initial commit"
    echo.
) else (
    echo Git repository found. Adding changes...
    git add .
    git commit -m "Update for deployment"
    echo.
)

echo Next steps:
echo 1. Create a GitHub repository at: https://github.com/new
echo 2. Run: git remote add origin https://github.com/YOUR_USERNAME/ai-assistant.git
echo 3. Run: git push -u origin main
echo 4. Go to: https://share.streamlit.io
echo 5. Deploy your app and add your OpenAI API key in secrets
echo.

echo ✅ Ready for deployment!
pause
