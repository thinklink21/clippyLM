# Push repository to Git (instructions)

Follow these steps locally to push this project to a Git hosting service (GitHub/GitLab).

1) Review `.gitignore` to confirm large files and models are excluded. Important patterns added:

- `.ollama/`
- `.ollama/models/`
- `models/`
- `*.gguf`, `*.safetensors`, `*.bin`, `*.pt`

2) (Optional) Create a GitHub repository using `gh` (GitHub CLI):

```bash
# Install GitHub CLI if needed
brew install gh

# Create a public repo and set it as remote
cd /Users/johnlink/Desktop/clippy
gh repo create USERNAME/REPO --public --source=. --remote=origin --push
```

3) Or manually add a remote and push:

```bash
cd /Users/johnlink/Desktop/clippy
# Initialize and commit (if not committed already)
./git_init_and_push.sh "Initial commit: Clippy desktop agent" main

# Add remote (replace with your repo URL)
# SSH example:
# git remote add origin git@github.com:USERNAME/REPO.git
# HTTPS example:
# git remote add origin https://github.com/USERNAME/REPO.git

# Push to remote
git push -u origin main
```

4) Notes about authentication

- For SSH, ensure your SSH key is added to your Git hosting account.
- For HTTPS, you may be prompted for username/password or a personal access token.
- Alternatively use `gh auth login` to authenticate with GitHub CLI.

5) Large models

- Model files used by Ollama (under `~/.ollama/models` or `.ollama/models`) are large and should NOT be committed to git.
- If you need to reference model names in the repo, add a small README note or config file listing the model name (e.g., `llm_integration.py` default).
- For sharing models, use remote hosting or instruct collaborators to `ollama pull <model>`.

6) Verify remote

```bash
# Show remotes
git remote -v

# Verify push
git push origin main
```

If you want, I can:
- Create the initial commit locally for you (I will not push without your credentials)
- Create a GitHub repo via `gh` if you authorize me to run it

