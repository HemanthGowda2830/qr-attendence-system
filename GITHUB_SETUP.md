# GitHub Upload Instructions

This guide will help you upload your QR Attendance System project to GitHub.

## Prerequisites

1. **Install Git** (if not already installed)
   - Download from: https://git-scm.com/download/win
   - Run the installer with default settings
   - Restart your terminal/command prompt after installation

2. **Create a GitHub Account** (if you don't have one)
   - Go to: https://github.com/signup
   - Create a free account

## Quick Setup (Automated)

1. **Run the setup script:**
   ```bash
   cd qr_attendance_project
   setup_git.bat
   ```

2. **Follow the on-screen instructions**

## Manual Setup

If you prefer to do it manually, follow these steps:

### Step 1: Initialize Git Repository

Open PowerShell or Command Prompt in the `qr_attendance_project` folder and run:

```bash
git init
git add .
git commit -m "Initial commit: QR Attendance System with enhanced UI and professional styling"
```

### Step 2: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `qr-attendance-system` (or your preferred name)
3. Description: "A modern QR code-based attendance management system built with Django"
4. Choose **Public** or **Private**
5. **DO NOT** check "Initialize this repository with a README"
6. Click **"Create repository"**

### Step 3: Connect and Push

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add your GitHub repository as remote (replace YOUR_USERNAME and YOUR_REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Rename branch to main (if needed)
git branch -M main

# Push your code to GitHub
git push -u origin main
```

### Step 4: Verify

1. Go to your GitHub repository page
2. You should see all your files uploaded
3. The README.md will be displayed on the main page

## Authentication

If you're asked for credentials:

- **Username**: Your GitHub username
- **Password**: You'll need to use a **Personal Access Token** (not your GitHub password)

### Creating a Personal Access Token:

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name (e.g., "QR Attendance Project")
4. Select scopes: Check `repo` (full control of private repositories)
5. Click "Generate token"
6. **Copy the token immediately** (you won't see it again)
7. Use this token as your password when pushing

## Alternative: Using GitHub Desktop

If you prefer a GUI:

1. Download GitHub Desktop: https://desktop.github.com/
2. Sign in with your GitHub account
3. Click "File" → "Add Local Repository"
4. Navigate to `qr_attendance_project` folder
5. Click "Publish repository"
6. Choose name and visibility
7. Click "Publish Repository"

## Troubleshooting

### "git is not recognized"
- Git is not installed or not in PATH
- Install Git from https://git-scm.com/download/win
- Restart your terminal after installation

### "Permission denied" or "Authentication failed"
- Use Personal Access Token instead of password
- Make sure you have the correct repository URL

### "Repository not found"
- Check that the repository name and username are correct
- Make sure the repository exists on GitHub

### "Failed to push"
- Make sure you've committed your changes first
- Check your internet connection
- Verify your GitHub credentials

## What Gets Uploaded

The `.gitignore` file ensures these are **NOT** uploaded:
- `venv/` folder (virtual environment)
- `__pycache__/` folders
- `db.sqlite3` (database file)
- `.env` files (if any)
- IDE configuration files

## After Upload

Once uploaded, you can:
- Share the repository URL with others
- Clone it on other machines
- Set up CI/CD pipelines
- Deploy to cloud platforms
- Collaborate with others

## Need Help?

If you encounter any issues:
- Check GitHub documentation: https://docs.github.com
- Contact: hemanthgowda2906@gmail.com

---

**Good luck with your project! 🚀**

