# GitHub submission steps (Windows PowerShell)

The GitHub account connected for this workspace currently has no PeopleCore repository. Create an empty repository named `PeopleCore` under your account before pushing. Do not initialize it with a README, license, or `.gitignore` because this project already has those files.

From the PeopleCore directory, run:

```powershell
cd "$env:USERPROFILE\OneDrive\Desktop\PeopleCore"

# Confirm secrets are ignored and the sample file is the only env file tracked
git check-ignore .env
git status --short

# Initialize only if this folder does not already have a Git repository
if (-not (Test-Path .git)) { git init -b main }

git add -A
git status --short

# Verify .env is NOT staged before committing
if (git diff --cached --name-only | Select-String -SimpleMatch '.env') {
  throw 'A .env file appears staged. Unstage it before committing.'
}

git commit -m "Complete PeopleCore HRMS assessment baseline"

# Use the exact URL displayed by GitHub after creating the empty repository
git remote add origin https://github.com/Shan-2hub/PeopleCore.git
git push -u origin main
```

If `origin` already exists, inspect it with `git remote -v` and use `git remote set-url origin https://github.com/Shan-2hub/PeopleCore.git` only when it points to the wrong repository. Do not use `git push --force`.

After the push, open the repository's **Actions** tab and confirm the `PeopleCore quality gates` workflow completes. Fix any failed job before submitting the repository URL. Never commit `.env`, real employee records, or real payroll information.
