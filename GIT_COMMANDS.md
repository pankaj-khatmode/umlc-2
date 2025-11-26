# Git Commands to Upload to GitHub

## Step 1: Initialize Git Repository (if not already done)

```bash
cd /e/Project/universal_compiler
git init
```

## Step 2: Create .gitignore File

Before committing, create a `.gitignore` file to exclude unnecessary files:

```bash
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/
dist/
build/

# Node
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Temp files
*.tmp
*.temp
tmp/
temp/

# Environment variables
.env
.env.local
EOF
```

## Step 3: Add All Files to Git

```bash
git add .
```

## Step 4: Create Initial Commit

```bash
git commit -m "Initial commit: Universal Multi-Language Compiler

- Added FastAPI backend with support for Python, Java, JavaScript, C, C++
- Added React frontend with Monaco editor
- Implemented execution history, code templates, and copy output features
- Added dark/light theme support
- Included comprehensive documentation"
```

## Step 5: Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository (e.g., `universal-compiler`)
3. **DO NOT** initialize with README, .gitignore, or license
4. Copy the repository URL (e.g., `https://github.com/yourusername/universal-compiler.git`)

## Step 6: Add Remote Repository

```bash
# Replace YOUR_USERNAME and YOUR_REPO_NAME with your actual GitHub username and repo name
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

## Step 7: Rename Branch to 'main' (if needed)

```bash
git branch -M main
```

## Step 8: Push to GitHub

```bash
git push -u origin main
```

## Alternative: Using SSH (Recommended for frequent pushes)

If you have SSH keys set up:

```bash
# Add remote with SSH
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git

# Push
git push -u origin main
```

## Complete Command Sequence (Copy & Paste)

```bash
# Navigate to project
cd /e/Project/universal_compiler

# Initialize git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Universal Multi-Language Compiler"

# Add remote (REPLACE WITH YOUR REPO URL)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

## Future Updates

After the initial push, use these commands for updates:

```bash
# Check status
git status

# Add changed files
git add .

# Commit changes
git commit -m "Description of your changes"

# Push to GitHub
git push
```

## Troubleshooting

### If you get "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

### If you need to force push (use carefully!)
```bash
git push -f origin main
```

### If you need to pull first
```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

## Verify Upload

After pushing, visit:
```
https://github.com/YOUR_USERNAME/YOUR_REPO_NAME
```

You should see all your project files!

## Optional: Add README Badge

Add this to your README.md for a nice badge:

```markdown
![GitHub](https://img.shields.io/github/license/YOUR_USERNAME/YOUR_REPO_NAME)
![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/YOUR_REPO_NAME)
```
