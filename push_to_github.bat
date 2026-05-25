@echo off
title Git Push Automator
cls
echo ==================================================
echo 🚀 Git Push Automator for DSA Training
echo ==================================================
echo.

:: Check Git installation
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Git is not installed or not in your system PATH.
    echo Please install Git and try again.
    pause
    exit /b
)

:: Initialize git if not already
if not exist ".git" (
    echo [INFO] Git is not initialized. Initializing...
    git init
    git branch -M main
)

:: Handle remote repository
git remote get-url origin >temp_url.txt 2>nul
if %errorlevel% neq 0 (
    echo [INFO] No remote URL configured.
    set /p REPO_URL="Enter your GitHub Repository URL: "
    git remote add origin %REPO_URL%
) else (
    set /p CURRENT_URL=<temp_url.txt
    if exist temp_url.txt del temp_url.txt
    echo [INFO] Current GitHub URL: %CURRENT_URL%
    echo.
    set /p CHANGE_URL="Do you want to change this URL? (y/n) [n]: "
    if "%CHANGE_URL%"=="y" (
        set /p NEW_URL="Enter new GitHub Repository URL: "
        git remote set-url origin %NEW_URL%
    )
)
if exist temp_url.txt del temp_url.txt

:: Stage files
echo.
echo [INFO] Staging all files...
git add .

:: Commit
echo.
set /p COMMIT_MSG="Enter commit message [Update DSA training files]: "
if "%COMMIT_MSG%"=="" (
    set COMMIT_MSG=Update DSA training files
)
git commit -m "%COMMIT_MSG%"

:: Push
echo.
echo [INFO] Pushing to GitHub...
:: Get branch name
git branch --show-current >temp_branch.txt 2>nul
set /p BRANCH=<temp_branch.txt
if exist temp_branch.txt del temp_branch.txt
if "%BRANCH%"=="" set BRANCH=main

git push -u origin %BRANCH%

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] Successfully pushed updates to GitHub!
) else (
    echo.
    echo [ERROR] Push failed. 
    echo If this is a new repository, double-check your repository URL.
    echo If you have conflicting changes on GitHub, you may need to run 'git pull origin %BRANCH% --rebase' first.
)

echo.
pause
