#!/bin/bash

# GitHub Repository Setup Script
# Creates and uploads the auto-dev-server-demo-repo

echo "🚀 Setting up auto-dev-server-demo-repo for GitHub"

cd /c/0713/v2_architecture/github-repo-setup

# Initialize git
git init
git config user.name "Toti85"
git config user.email "your-email@example.com"

# Add all files
git add .

# Commit
git commit -m "Initial demo repository with Node.js, Flask, and Django projects for auto-dev-server module"

echo "✅ Local git repository created"
echo ""
echo "📋 Next steps:"
echo "1. Go to GitHub.com"
echo "2. Create new repository: 'auto-dev-server-demo-repo'"
echo "3. Run these commands:"
echo ""
echo "   git remote add origin https://github.com/Toti85/auto-dev-server-demo-repo.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "4. Then the Coder template will successfully clone from GitHub!"
