# 🔧 Git Installation & Push Guide

## ⚠️ Git Not Found

Git is not currently installed on your system. You need to install it before pushing code to GitHub.

---

## 📥 Installation Steps

### Step 1: Download Git Installer

1. **Visit**: https://git-scm.com/download/win
2. **Click**: Download (automatically downloads latest version)
3. **Wait**: File downloads (usually `Git-x.xx.x-64-bit.exe`)

### Step 2: Run the Installer

1. **Double-click** the downloaded `.exe` file
2. **Click "Yes"** if prompted by User Account Control
3. **Follow** the installer prompts:
   - Click "Next" on the welcome screen
   - Select installation path (default is fine)
   - Click "Next" to continue
   - Keep selecting "Next" through all options
   - Click "Install"
4. **Wait** for installation to complete
5. **Click "Finish"**

### Step 3: Verify Installation

**Close and reopen PowerShell**, then run:
```powershell
git --version
```

If you see a version number (like `git version 2.43.0`), Git is installed!

---

## 🚀 After Git Installation

Once Git is installed, come back and run these commands:

```powershell
cd c:\Users\mlepa\fnol-agent

# Configure Git (one-time setup)
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Initialize repository
git init

# Add remote
git remote add origin https://github.com/LEPAKSHI123456/synapx.git

# Add all files
git add .

# Create commit
git commit -m "Initial commit: FNOL Agent with Azure integration"

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

When prompted for password, enter your **GitHub Personal Access Token** (not your password).

---

## 🔑 Create GitHub Personal Access Token

If you don't have one:

1. **Go to**: https://github.com/settings/tokens
2. **Click**: "Generate new token"
3. **Select**: "Generate new token (classic)"
4. **Fill in**:
   - Token name: `Git Push Token`
   - Expiration: 90 days or custom
   - Select scopes: Check `repo` and `workflow`
5. **Click**: "Generate token"
6. **Copy**: The token immediately (you won't see it again!)
7. **Save**: Somewhere safe for the push command

---

## ✅ Quick Summary

### You Need:
1. ✅ Git installed (download from git-scm.com)
2. ✅ GitHub account (already have)
3. ✅ GitHub Personal Access Token
4. ✅ Project folder (c:\Users\mlepa\fnol-agent)

### Then:
1. Close PowerShell
2. Restart PowerShell
3. Run the push commands above
4. Enter your GitHub token when prompted
5. Done! ✨

---

## ⏱️ Total Time

- **Git Installation**: 5 minutes
- **GitHub Token Creation**: 2 minutes
- **Push Commands**: 2 minutes
- **Total**: ~10 minutes

---

**Once Git is installed, your code will push to GitHub in just a few seconds!**

---

### 🆘 Troubleshooting

**Q: PowerShell still says "git not found"?**
A: Close PowerShell completely, then reopen it fresh. Windows needs to refresh the PATH.

**Q: Authentication failed?**
A: Make sure you're using the Personal Access Token, not your password.

**Q: Command not found after install?**
A: Restart your computer, then try again.

---

**Next: Install Git, then come back and run the push commands!** 🚀
