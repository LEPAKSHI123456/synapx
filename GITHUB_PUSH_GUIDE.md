# GitHub Push Instructions for FNOL Agent

## 📌 Prerequisites

1. **Git Installation**: Download and install from [git-scm.com](https://git-scm.com)
   - Windows: Run installer and follow prompts
   - macOS: `brew install git`
   - Linux: `sudo apt-get install git`

2. **GitHub Account**: Create account at [github.com](https://github.com)

3. **Repository**: Already created at https://github.com/LEPAKSHI123456/synapx.git

4. **SSH Key Setup** (Recommended):
   ```bash
   # Generate SSH key (if you don't have one)
   ssh-keygen -t ed25519 -C "your_email@example.com"
   
   # Add to GitHub: Settings > SSH and GPG Keys > New SSH Key
   ```

---

## 🚀 Step-by-Step: Push Code to GitHub

### Step 1: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

### Step 2: Initialize Git Repository

```bash
cd c:\Users\mlepa\fnol-agent

# Initialize git
git init

# Configure for your repository
git remote add origin https://github.com/LEPAKSHI123456/synapx.git
```

### Step 3: Add Files to Git

```bash
# Add all files except those in .gitignore
git add .

# Verify files to be committed
git status
```

### Step 4: Create Initial Commit

```bash
git commit -m "Initial commit: FNOL Agent with Azure integration

- Complete FNOL document processing system
- Web UI with single and batch processing
- Azure Foundry API integration
- Robust encoding handling
- Intelligent claim routing engine
- Comprehensive documentation"
```

### Step 5: Push to GitHub

```bash
# Push to main branch
git branch -M main
git push -u origin main

# Enter GitHub credentials when prompted
# Or use SSH key if configured
```

---

## 🔐 Authentication Options

### Option A: Personal Access Token (Recommended for HTTPS)

1. Go to GitHub Settings > Developer settings > Personal access tokens
2. Click "Generate new token"
3. Select scopes: `repo`, `workflow`
4. Copy token
5. When git asks for password, paste token instead

### Option B: SSH Key (Most Secure)

```bash
# Check if key exists
ls ~/.ssh/id_ed25519

# If not, generate:
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to SSH agent:
# Windows (Git Bash):
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub:
# Copy: cat ~/.ssh/id_ed25519.pub
# Settings > SSH Keys > New SSH Key
```

Then use SSH URL for clone:
```bash
git remote set-url origin git@github.com:LEPAKSHI123456/synapx.git
```

### Option C: GitHub CLI

```bash
# Install: https://cli.github.com/
gh auth login
# Follow prompts to authenticate

# Then just use git normally
```

---

## 📤 Full Push Workflow

### Complete Commands (Windows PowerShell)

```powershell
# Navigate to project
cd c:\Users\mlepa\fnol-agent

# Initialize git
git init

# Add remote
git remote add origin https://github.com/LEPAKSHI123456/synapx.git

# Configure user
git config user.name "Your Name"
git config user.email "your_email@example.com"

# Add all files
git add .

# Verify
git status

# Create commit
git commit -m "Initial commit: FNOL Agent with Azure integration

Features:
- Intelligent document processing
- Multi-format file support
- Azure Foundry API integration
- Web-based UI
- Batch processing capability
- Comprehensive documentation"

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

### Complete Commands (macOS/Linux Bash)

```bash
# Navigate to project
cd ~/fnol-agent

# Initialize git
git init

# Add remote
git remote add origin https://github.com/LEPAKSHI123456/synapx.git

# Configure user
git config user.name "Your Name"
git config user.email "your_email@example.com"

# Add all files
git add .

# Create commit
git commit -m "Initial commit: FNOL Agent with Azure integration"

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## 🔄 After Initial Push

### For Future Updates

```bash
# Make changes to files

# Check status
git status

# Stage changes
git add .

# Commit
git commit -m "Description of changes"

# Push
git push origin main
```

### Create New Feature Branch

```bash
# Create branch
git checkout -b feature/new-feature

# Make changes
git add .
git commit -m "Add new feature"

# Push branch
git push origin feature/new-feature

# Create Pull Request on GitHub
```

---

## 📋 Verification Checklist

After pushing, verify on GitHub:

- [ ] Repository shows all files
- [ ] README.md displays properly
- [ ] .gitignore is working (no .env, __pycache__, venv/)
- [ ] All documentation files present
- [ ] Source code files in src/ folder
- [ ] Static files (css, js) present
- [ ] Sample documents in documents/ folder

---

## 🐛 Troubleshooting

### "Failed to authenticate"

```bash
# Clear git credentials
git credential reject
git credential-osxkeychain erase
```

Then try push again.

### "fatal: not a git repository"

```bash
# Make sure you're in the right directory
cd c:\Users\mlepa\fnol-agent

# Re-initialize git
git init
git remote add origin https://github.com/LEPAKSHI123456/synapx.git
```

### "fatal: 'origin' does not appear to be a 'git' repository"

```bash
# Check remote
git remote -v

# If empty, add remote
git remote add origin https://github.com/LEPAKSHI123456/synapx.git
```

### "Updates were rejected because the remote contains work"

```bash
# Pull latest changes first
git pull origin main

# Resolve any conflicts
# Then try push again
git push origin main
```

### Large File Error

The .gitignore should prevent large files from being committed. If you get errors:

```bash
# Remove cached files
git rm --cached .

# Re-add with .gitignore
git add .
git commit -m "Remove large files"
git push origin main
```

---

## 🔒 Important Security Notes

### Never Commit These Files:

❌ `.env` - Contains API keys
❌ `credentials.json` - Contains secrets
❌ `*.pem` or `*.key` - Private keys
❌ `venv/` - Virtual environment
❌ `__pycache__/` - Python cache

### Already in .gitignore:

✅ Environment files (.env, .env.local)
✅ Python cache (__pycache__)
✅ Virtual environments (venv/)
✅ IDE settings (.vscode/, .idea/)
✅ OS files (.DS_Store, Thumbs.db)

---

## 📊 Repository Statistics

After initial push, your GitHub repo will show:

- **Language**: Python (primary)
- **Files**: 20+ files and directories
- **Lines of Code**: ~2000+
- **Documentation**: ~500+ lines

---

## 🎯 Next Steps

1. **Push Code** (this guide)
2. **Add License** to repository
3. **Add Topics** on GitHub (fnol, insurance, automation, azure)
4. **Enable Issues** for bug tracking
5. **Add Contributors** information
6. **Create Releases** for versioning

---

## 📚 Additional Resources

- Git Documentation: https://git-scm.com/doc
- GitHub Guides: https://guides.github.com/
- SSH Keys Guide: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

---

## ⏱️ Estimated Time

- First-time setup: 5-10 minutes
- Initial push: 2-5 minutes
- Verification: 2 minutes

**Total**: ~10-15 minutes

---

**Repository**: https://github.com/LEPAKSHI123456/synapx  
**Status**: Ready to push ✅
