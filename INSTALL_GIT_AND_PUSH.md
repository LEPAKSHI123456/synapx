# 🚀 Git Installation & GitHub Push - Complete Guide

## ⚠️ Current Issue

Git is not installed on your system. This is required to push code to GitHub.

---

## ✅ Solution: 3 Steps

### **Step 1: Install Git (5 minutes)**

#### Option A: Automatic Installation

If you have Chocolatey or Winget installed:

```powershell
# Using Winget (Windows 11+)
winget install Git.Git

# Or using Chocolatey
choco install git -y
```

#### Option B: Manual Installation

1. **Download** from: https://git-scm.com/download/win
2. **Run** the installer (click Next through all prompts)
3. **Finish** installation
4. **Restart** PowerShell

### **Step 2: Create GitHub Personal Access Token (2 minutes)**

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Name: `fnol-agent-push`
4. Expiration: 90 days
5. Select scopes: ✅ `repo` and ✅ `workflow`
6. Click "Generate token"
7. **Copy the token** and save it temporarily

### **Step 3: Push Your Code (2 minutes)**

#### Option A: Using Automatic Script

**After Git is installed**, just run:

```powershell
cd c:\Users\mlepa\fnol-agent
.\push_to_github.ps1
```

Then enter your GitHub Personal Access Token when prompted.

#### Option B: Manual Commands

```powershell
cd c:\Users\mlepa\fnol-agent

# Configure Git
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Initialize
git init
git remote add origin https://github.com/LEPAKSHI123456/synapx.git

# Add & commit
git add .
git commit -m "Initial commit: FNOL Agent with Azure integration"

# Set branch & push
git branch -M main
git push -u origin main
```

When prompted, enter your Personal Access Token (the one you created).

---

## 📋 Complete Checklist

- [ ] Git downloaded from https://git-scm.com/download/win
- [ ] Git installer executed
- [ ] PowerShell closed and reopened
- [ ] `git --version` shows version number
- [ ] GitHub Personal Access Token created
- [ ] Token copied and ready
- [ ] Push script run OR manual commands executed
- [ ] GitHub credentials entered
- [ ] Code pushed successfully ✨

---

## 🎯 Quick Download Links

| Item | URL |
|------|-----|
| Git Installer | https://git-scm.com/download/win |
| GitHub Settings | https://github.com/settings/tokens |
| Your Repository | https://github.com/LEPAKSHI123456/synapx |

---

## 🔧 Troubleshooting

### "Git not found after installing"
**Solution**: Close PowerShell completely and reopen it fresh. Windows needs to refresh the PATH.

### "Authentication failed"
**Solution**: 
- Make sure you're using the Personal Access Token, NOT your GitHub password
- Token should start with `ghp_`
- Ensure you selected `repo` scope

### "Remote already exists"
**Solution**: 
```powershell
git remote remove origin
git remote add origin https://github.com/LEPAKSHI123456/synapx.git
```

### "Push rejected"
**Solution**: 
- Check internet connection
- Verify repository URL is correct
- Ensure you have push access to the repository

---

## ⏱️ Timeline

| Step | Time |
|------|------|
| Download Git | 2 min |
| Install Git | 3 min |
| Reopen PowerShell | 1 min |
| Create Token | 2 min |
| Run Push Script | 2 min |
| Total | **~10 minutes** |

---

## 🎉 After Successful Push

You'll see:
```
[main (root-commit) xxxxx] Initial commit: FNOL Agent with Azure integration
 25 files changed, 5000 insertions(+)
...
To https://github.com/LEPAKSHI123456/synapx.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

Then visit: https://github.com/LEPAKSHI123456/synapx

Your code will be there! ✨

---

## 📞 Files You Have

### Push Scripts (Ready to Use)
- `push_to_github.ps1` - PowerShell script (recommended)
- `push_to_github.bat` - Batch file alternative

### Guides
- `GIT_INSTALL_GUIDE.md` - Git installation guide
- `START_HERE.md` - Quick overview
- `QUICK_PUSH.md` - Quick reference

### Documentation (Main)
- `README.md` - Full documentation
- All other supporting docs

---

## 🚀 Next Actions

1. **Download Git** from https://git-scm.com/download/win
2. **Install Git** (click Next through all prompts)
3. **Restart PowerShell**
4. **Create GitHub Token** at https://github.com/settings/tokens
5. **Run Push Script**:
   ```powershell
   cd c:\Users\mlepa\fnol-agent
   .\push_to_github.ps1
   ```
6. **Enter Token** when prompted
7. **Check GitHub** - Your code is there!

---

## ✨ That's It!

Once Git is installed, you're just one script away from pushing to GitHub!

**Total time: ~10 minutes**

---

*Created: December 15, 2025*  
*Status: Ready for Git Installation*
