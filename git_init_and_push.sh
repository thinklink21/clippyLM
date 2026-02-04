#!/usr/bin/env bash
set -e

# Run from repo root: /Users/johnlink/Desktop/clippy
# Initialize git, create initial commit, and push to remote (replace placeholders)

git init
git add .
GIT_MSG="${1:-Initial commit: Clippy desktop agent}"
git commit -m "$GIT_MSG"

# Set branch name (default: main)
BRANCH=${2:-main}
git branch -M "$BRANCH"

# Add remote (replace URL below) and push
# Use SSH: git@github.com:USERNAME/REPO.git
# Or HTTPS: https://github.com/USERNAME/REPO.git
# Example:
# git remote add origin git@github.com:USERNAME/REPO.git
# git push -u origin main

echo "Created local commit. Add a remote and push using the example commands in PUSH_INSTRUCTIONS.md"
