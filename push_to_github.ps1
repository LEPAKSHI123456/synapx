#!/usr/bin/env powershell

# FNOL Agent - GitHub Push Script
# This script pushes your code to GitHub

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "FNOL Agent - GitHub Push Script" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Check if Git is installed
try {
    $gitVersion = git --version 2>$null
    Write-Host "✓ Git found: $gitVersion" -ForegroundColor Green
}
catch {
    Write-Host "Error: Git is not installed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Git first:" -ForegroundColor Yellow
    Write-Host "https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "After installing Git:" -ForegroundColor Yellow
    Write-Host "1. Close PowerShell completely" -ForegroundColor Yellow
    Write-Host "2. Reopen PowerShell" -ForegroundColor Yellow
    Write-Host "3. Run this script again" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Configure Git
Write-Host "Configuring Git..." -ForegroundColor Cyan
git config --global user.name "FNOL Agent User"
git config --global user.email "fnol@example.com"

# Initialize repository
Write-Host "Initializing repository..." -ForegroundColor Cyan
git init

# Add remote
Write-Host "Adding GitHub remote..." -ForegroundColor Cyan
git remote add origin https://github.com/LEPAKSHI123456/synapx.git

# Add all files
Write-Host "Adding files..." -ForegroundColor Cyan
git add .

# Create commit
Write-Host "Creating commit..." -ForegroundColor Cyan
git commit -m "Initial commit: FNOL Agent with Azure integration"

# Set main branch
Write-Host "Setting branch to main..." -ForegroundColor Cyan
git branch -M main

# Push to GitHub
Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Ready to push! Enter your GitHub Personal Access Token" -ForegroundColor Yellow
Write-Host "when prompted for password (NOT your GitHub password)" -ForegroundColor Yellow
Write-Host ""
Write-Host "Get token from: https://github.com/settings/tokens" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host "✓ SUCCESS! Code pushed to GitHub!" -ForegroundColor Green
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Your repository is now at:" -ForegroundColor Green
    Write-Host "https://github.com/LEPAKSHI123456/synapx" -ForegroundColor Cyan
    Write-Host ""
}
else {
    Write-Host ""
    Write-Host "Push failed! Check the error above." -ForegroundColor Red
    Write-Host ""
    Write-Host "Common issues:" -ForegroundColor Yellow
    Write-Host "- Wrong GitHub credentials" -ForegroundColor Yellow
    Write-Host "- Personal Access Token needed (not password)" -ForegroundColor Yellow
    Write-Host "- Check internet connection" -ForegroundColor Yellow
}

Read-Host "Press Enter to exit"
