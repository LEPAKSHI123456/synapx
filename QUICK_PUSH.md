# Quick GitHub Push - 5 Minutes

## 🎯 The Fastest Way to Push

### 1️⃣ Install Git (if needed)
Download: https://git-scm.com/download/win

### 2️⃣ Open PowerShell in Project Folder

```
Right-click folder > Open with PowerShell
OR
cd c:\Users\mlepa\fnol-agent
```

### 3️⃣ Copy-Paste This (all at once):

```powershell
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
git init
git remote add origin https://github.com/LEPAKSHI123456/synapx.git
git add .
git commit -m "Initial commit: FNOL Agent with Azure integration"
git branch -M main
git push -u origin main
```

### 4️⃣ Enter GitHub Credentials

- **Username**: Your GitHub username
- **Password**: Your GitHub Personal Access Token

(Or use SSH if configured)

---

## ✅ Verification

After pushing, visit:
https://github.com/LEPAKSHI123456/synapx

You should see all your files there!

---

## 🆘 If You Get Stuck

### "fatal: not a git repository"
Make sure you're in the right folder:
```
cd c:\Users\mlepa\fnol-agent
```

### "Authentication failed"
Use Personal Access Token instead of password:
1. GitHub > Settings > Developer settings > Personal access tokens
2. Generate new token with `repo` scope
3. Copy token
4. When git asks for password, paste the token

### "fatal: Could not read from remote repository"
Check if remote is added:
```
git remote -v
```

If not:
```
git remote add origin https://github.com/LEPAKSHI123456/synapx.git
```

---

## 📋 Full Details

See: GITHUB_PUSH_GUIDE.md for complete instructions

---

**That's it! Your code is now on GitHub! 🎉**
