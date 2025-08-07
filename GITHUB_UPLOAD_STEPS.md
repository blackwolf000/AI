# GitHub Upload Steps

Follow these steps to upload your code to GitHub:

## Step 1: Create a GitHub Account (if you don't have one)

1. Go to https://github.com/
2. Click "Sign up"
3. Follow the instructions to create your account

## Step 2: Create a New Repository on GitHub

1. Log in to your GitHub account
2. Click the "+" icon in the top right https://github.com/blackwolf000/AIcorner
3. Select "New repository"
4. Give your repository a name (e.g., "ai-chat-system")
5. Optionally add a description
6. Choose if it should be Public (recommended) or Private
7. Do NOT initialize with a README (we'll use our own)
8. Click "Create repository"

## Step 3: Set Up Remote Origin and Push Code

After creating the repository, you'll see a page with setup instructions. Copy the HTTPS URL of your repository (it should look like `https://github.com/yourusername/repository-name.git`).

In your terminal, run the following commands:

```bash
# Set the remote origin (replace the URL with your actual repository URL)
git remote add origin https://github.com/yourusername/repository-name.git

# Rename the branch to main (if needed)
git branch -M main

# Push the code to GitHub
git push -u origin main
```

## Step 4: Verify the Upload

1. Go to your GitHub repository page
2. Refresh the page to see the uploaded files
3. You should see all your project files and the commit history

## Troubleshooting

### Authentication Issues

If you encounter authentication issues when pushing, you may need to:
1. Use your GitHub username and password (for HTTPS)
2. Set up SSH keys for password-less authentication

### Large Files

If you have large files, consider using Git LFS (Large File Storage).

### File Permissions

On Linux/Mac, ensure scripts have execute permissions:

```bash
chmod +x run_ai.sh
```

## Alternative: Install GitHub CLI

If you'd like to use GitHub CLI for future operations, you can install it by running `git-installer.exe` which is included in your project directory.

After installation, you can use commands like:
- `gh repo create` to create repositories
- `gh repo push` to push code
- And many other GitHub CLI commands
