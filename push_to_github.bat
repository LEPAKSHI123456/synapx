@echo off
REM FNOL Agent - GitHub Push Script
REM This script pushes your code to GitHub

echo.
echo ============================================================
echo FNOL Agent - GitHub Push Script
echo ============================================================
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo Error: Git is not installed!
    echo.
    echo Please install Git first:
    echo https://git-scm.com/download/win
    echo.
    echo After installing Git, close and reopen this command prompt,
    echo then run this script again.
    echo.
    pause
    exit /b 1
)

echo ✓ Git found!
echo.

REM Configure Git
echo Configuring Git...
git config --global user.name "FNOL Agent User"
git config --global user.email "fnol@example.com"

REM Initialize repository
echo Initializing repository...
git init

REM Add remote
echo Adding GitHub remote...
git remote add origin https://github.com/LEPAKSHI123456/synapx.git

REM Add all files
echo Adding files...
git add .

REM Create commit
echo Creating commit...
git commit -m "Initial commit: FNOL Agent with Azure integration

- Intelligent FNOL document processing
- Multi-format file support (TXT, PDF, DOC, DOCX)
- Azure Foundry API integration
- Web-based UI with batch processing
- Comprehensive documentation (800+ lines)
- Robust encoding handling
- Production-ready security"

REM Set main branch
echo Setting branch to main...
git branch -M main

REM Push to GitHub
echo.
echo ============================================================
echo Ready to push! Enter your GitHub Personal Access Token
echo when prompted for password (NOT your GitHub password)
echo.
echo Get token from: https://github.com/settings/tokens
echo ============================================================
echo.

git push -u origin main

if errorlevel 1 (
    echo.
    echo Push failed! Check the error above.
    echo.
    echo Common issues:
    echo - Wrong GitHub credentials
    echo - Personal Access Token needed (not password)
    echo - Check internet connection
) else (
    echo.
    echo ============================================================
    echo ✓ SUCCESS! Code pushed to GitHub!
    echo ============================================================
    echo.
    echo Your repository is now at:
    echo https://github.com/LEPAKSHI123456/synapx
    echo.
)

pause
