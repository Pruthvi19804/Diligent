# GitHub Repository Setup Commands

## Step 1: Initialize Git (Already Done)
```bash
cd synthetic-ecom-system
git init
```

## Step 2: Add and Commit Files
```bash
# Add all project files (CSV and DB files are ignored by .gitignore)
git add .

# Create initial commit
git commit -m "Initial commit: Synthetic e-commerce system with data generation, SQLite ingestion, and reporting"
```

## Step 3: Connect to GitHub Repository

### Option A: Create repository on GitHub first, then connect
```bash
# Create a new repository on GitHub (via web interface), then:
git remote add origin https://github.com/YOUR_USERNAME/synthetic-ecom-system.git
git branch -M main
git push -u origin main
```

### Option B: Using GitHub CLI (if installed)
```bash
# Create repository and push in one command
gh repo create synthetic-ecom-system --public --source=. --remote=origin --push
```

## Step 4: Push to GitHub
```bash
# If you've already added the remote:
git push -u origin main
```

## Complete Command Sequence

Here's the complete sequence if starting fresh:

```bash
# 1. Navigate to project directory
cd synthetic-ecom-system

# 2. Initialize git (if not already done)
git init

# 3. Add all files
git add .

# 4. Create initial commit
git commit -m "Initial commit: Synthetic e-commerce system"

# 5. Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/synthetic-ecom-system.git

# 6. Rename branch to main (if needed)
git branch -M main

# 7. Push to GitHub
git push -u origin main
```

## Notes

- The `.gitignore` file is configured to ignore:
  - `__pycache__/` directories
  - `*.db`, `*.sqlite`, `*.sqlite3` files
  - `*.csv` files
  - Virtual environment directories
  - Other common Python artifacts

- Only source code files (`.py`), configuration files (`.txt`, `.md`), and `.gitignore` will be pushed to GitHub.
- Generated data files (CSV) and database files (DB) remain local and are not tracked by Git.

