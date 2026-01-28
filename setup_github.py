#!/usr/bin/env python3
"""
GitHub Setup Helper Script
This script helps you prepare your project for GitHub and Streamlit Cloud deployment
"""

import os
import sys
import subprocess
import shutil

def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60 + "\n")

def check_git_installed():
    """Check if git is installed"""
    try:
        subprocess.run(["git", "--version"], capture_output=True, check=True)
        print("✅ Git is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git is NOT installed")
        print("\n📥 Please install Git:")
        print("   Windows: https://git-scm.com/download/win")
        print("   macOS: brew install git")
        print("   Linux: sudo apt-get install git")
        return False

def check_required_files():
    """Check if all required files exist"""
    required_files = [
        "personal_powerbi.py",
        "requirements.txt",
        "README.md",
        ".gitignore"
    ]
    
    required_dirs = [
        ".streamlit"
    ]
    
    print("Checking required files...")
    all_present = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_present = False
    
    for dir in required_dirs:
        if os.path.exists(dir):
            print(f"✅ {dir}/ directory")
        else:
            print(f"❌ {dir}/ directory - MISSING")
            all_present = False
    
    return all_present

def init_git_repo():
    """Initialize git repository"""
    if os.path.exists(".git"):
        print("ℹ️  Git repository already initialized")
        return True
    
    try:
        subprocess.run(["git", "init"], check=True)
        print("✅ Git repository initialized")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to initialize git repository")
        return False

def setup_git_config():
    """Set up git configuration"""
    print("\nGit Configuration:")
    
    try:
        # Check if user name is set
        result = subprocess.run(
            ["git", "config", "user.name"],
            capture_output=True,
            text=True
        )
        
        if not result.stdout.strip():
            name = input("Enter your name for Git commits: ")
            subprocess.run(["git", "config", "user.name", name], check=True)
            print(f"✅ Set user name: {name}")
        else:
            print(f"✅ Git user name: {result.stdout.strip()}")
        
        # Check if user email is set
        result = subprocess.run(
            ["git", "config", "user.email"],
            capture_output=True,
            text=True
        )
        
        if not result.stdout.strip():
            email = input("Enter your email for Git commits: ")
            subprocess.run(["git", "config", "user.email", email], check=True)
            print(f"✅ Set user email: {email}")
        else:
            print(f"✅ Git user email: {result.stdout.strip()}")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error setting up git config: {e}")
        return False

def add_and_commit_files():
    """Add and commit all files"""
    try:
        # Add all files
        subprocess.run(["git", "add", "."], check=True)
        print("✅ Files added to git")
        
        # Commit files
        subprocess.run(
            ["git", "commit", "-m", "Initial commit - Personal PowerBI Dashboard"],
            check=True
        )
        print("✅ Files committed")
        
        return True
    except subprocess.CalledProcessError:
        print("⚠️  No changes to commit (files might already be committed)")
        return True

def setup_remote_repo():
    """Set up remote repository"""
    print("\n" + "=" * 60)
    print("GitHub Repository Setup")
    print("=" * 60)
    
    print("\n📝 Please create a repository on GitHub:")
    print("   1. Go to: https://github.com/new")
    print("   2. Repository name: personal-powerbi-dashboard")
    print("   3. Choose 'Public' (required for free Streamlit Cloud)")
    print("   4. Do NOT initialize with README")
    print("   5. Click 'Create repository'")
    
    input("\nPress Enter after creating the GitHub repository...")
    
    username = input("\nEnter your GitHub username: ")
    repo_name = input("Enter repository name (default: personal-powerbi-dashboard): ") or "personal-powerbi-dashboard"
    
    remote_url = f"https://github.com/{username}/{repo_name}.git"
    
    try:
        # Check if remote already exists
        result = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(f"ℹ️  Remote 'origin' already exists: {result.stdout.strip()}")
            update = input("Update remote URL? (y/n): ")
            
            if update.lower() == 'y':
                subprocess.run(["git", "remote", "set-url", "origin", remote_url], check=True)
                print(f"✅ Remote URL updated to: {remote_url}")
        else:
            subprocess.run(["git", "remote", "add", "origin", remote_url], check=True)
            print(f"✅ Remote added: {remote_url}")
        
        return True, remote_url
    except subprocess.CalledProcessError:
        print("❌ Failed to set up remote repository")
        return False, None

def push_to_github():
    """Push code to GitHub"""
    print("\n📤 Pushing code to GitHub...")
    
    try:
        # Set default branch to main
        subprocess.run(["git", "branch", "-M", "main"], check=True)
        
        # Push to GitHub
        result = subprocess.run(
            ["git", "push", "-u", "origin", "main"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ Code pushed to GitHub successfully!")
            return True
        else:
            print("⚠️  Push may have failed. Error:")
            print(result.stderr)
            
            if "rejected" in result.stderr.lower():
                print("\n💡 Tip: The remote repository might not be empty.")
                print("   Try: git pull origin main --allow-unrelated-histories")
                print("   Then: git push -u origin main")
            
            return False
    except subprocess.CalledProcessError as e:
        print(f"❌ Error pushing to GitHub: {e}")
        return False

def print_deployment_instructions():
    """Print Streamlit Cloud deployment instructions"""
    print("\n" + "=" * 60)
    print("🚀 Next Steps: Deploy to Streamlit Cloud")
    print("=" * 60)
    
    print("""
1. Go to: https://share.streamlit.io
2. Click 'Sign up' and sign in with GitHub
3. Click 'New app'
4. Select your repository: personal-powerbi-dashboard
5. Branch: main
6. Main file: personal_powerbi.py
7. Click 'Deploy!'

📊 MongoDB Setup:
   - Use MongoDB Atlas (free tier available)
   - Go to: https://www.mongodb.com/cloud/atlas
   - Create cluster and get connection string
   - In Streamlit Cloud: Settings → Secrets
   - Add:
     [mongodb]
     connection_string = "your_connection_string_here"

📚 Full guide available in: GITHUB_STREAMLIT_DEPLOYMENT.md
    """)

def main():
    """Main function"""
    print_header("GitHub Setup Helper for Personal PowerBI Dashboard")
    
    # Step 1: Check Git installation
    print_header("Step 1: Checking Git Installation")
    if not check_git_installed():
        print("\n❌ Cannot proceed without Git. Please install it first.")
        sys.exit(1)
    
    # Step 2: Check required files
    print_header("Step 2: Checking Required Files")
    if not check_required_files():
        print("\n⚠️  Some required files are missing!")
        print("Make sure all project files are in the current directory.")
        proceed = input("\nProceed anyway? (y/n): ")
        if proceed.lower() != 'y':
            sys.exit(1)
    
    # Step 3: Initialize Git repository
    print_header("Step 3: Initializing Git Repository")
    if not init_git_repo():
        sys.exit(1)
    
    # Step 4: Set up Git config
    print_header("Step 4: Git Configuration")
    if not setup_git_config():
        sys.exit(1)
    
    # Step 5: Add and commit files
    print_header("Step 5: Committing Files")
    if not add_and_commit_files():
        sys.exit(1)
    
    # Step 6: Set up remote repository
    print_header("Step 6: Setting Up Remote Repository")
    success, remote_url = setup_remote_repo()
    if not success:
        sys.exit(1)
    
    # Step 7: Push to GitHub
    print_header("Step 7: Pushing to GitHub")
    
    proceed = input("\nReady to push code to GitHub? (y/n): ")
    if proceed.lower() == 'y':
        if push_to_github():
            print("\n✅ SUCCESS! Your code is now on GitHub!")
            print(f"Repository URL: {remote_url.replace('.git', '')}")
        else:
            print("\n⚠️  There was an issue with pushing to GitHub")
            print("You can try pushing manually later with:")
            print("   git push -u origin main")
    else:
        print("\n📝 To push manually later, run:")
        print("   git push -u origin main")
    
    # Step 8: Print deployment instructions
    print_deployment_instructions()
    
    print("\n" + "=" * 60)
    print("✅ Setup Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
