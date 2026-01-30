#!/bin/bash
# Git Story - Installation Script

echo "🚀 Installing Git Story..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    echo "   Please install Python 3.6 or higher first"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Found Python $PYTHON_VERSION"

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Error: Git is not installed"
    echo "   Please install git first"
    exit 1
fi

GIT_VERSION=$(git --version)
echo "✅ Found $GIT_VERSION"
echo ""

# Make script executable
chmod +x git_story.py
echo "✅ Made git_story.py executable"

# Get the current directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo ""
echo "📦 Installation complete!"
echo ""
echo "You can now use Git Story in three ways:"
echo ""
echo "1. Direct execution:"
echo "   $SCRIPT_DIR/git_story.py path/to/file.js"
echo ""
echo "2. From this directory:"
echo "   cd $SCRIPT_DIR"
echo "   ./git_story.py path/to/file.js"
echo ""
echo "3. Create an alias (add to ~/.bashrc or ~/.zshrc):"
echo "   alias git-story='python3 $SCRIPT_DIR/git_story.py'"
echo ""
echo "4. Install globally (optional):"
echo "   sudo ln -s $SCRIPT_DIR/git_story.py /usr/local/bin/git-story"
echo ""
echo "📖 For help and examples:"
echo "   ./git_story.py --help"
echo "   cat EXAMPLES.md"
echo ""
echo "Happy exploring! 🎉"
