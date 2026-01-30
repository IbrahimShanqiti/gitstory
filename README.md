# 📖 Git Story

A simple but powerful CLI tool that shows the complete evolution history of any file in your git repository.

## What It Does

Git Story analyzes the entire commit history of a specific file and presents it as a chronological "story" showing:

- **Every commit** that modified the file
- **Who made changes** and when
- **What changed** (lines added/removed)
- **Why it changed** (commit messages)
- **Summary statistics** (total changes, top contributors, etc.)

Perfect for:
- 🔍 Code archaeology - understanding how code evolved
- 👥 Team onboarding - see who worked on what
- 📊 Code reviews - get context on changes
- 🐛 Bug hunting - trace when issues were introduced

## Features

- ✨ **Beautiful Timeline View** - Chronological display of all changes
- 📊 **Summary Statistics** - Quick overview of file history
- 🔍 **Optional Diffs** - See actual code changes
- 🎯 **Limit Results** - Focus on recent history
- 🚀 **Zero Dependencies** - Uses only Python stdlib and git
- 🎨 **Smart Emojis** - Visual indicators for change types

## Installation

### Quick Start

1. Clone or download this repository
2. Make the script executable:

```bash
chmod +x git_story.py
```

3. Run it:

```bash
./git_story.py path/to/your/file.js
```

### Optional: Install Globally

To use `git-story` from anywhere:

```bash
# Create a symlink in your PATH
sudo ln -s $(pwd)/git_story.py /usr/local/bin/git-story
```

Now you can run:
```bash
git-story path/to/file.js
```

## Usage

### Basic Usage

Show the complete history of a file:

```bash
./git_story.py src/app.js
```

### With Diffs

Show code changes for each commit:

```bash
./git_story.py src/app.js --diff
```

### Limit Results

Show only the last 10 commits:

```bash
./git_story.py src/app.js --limit 10
```

### Combined Options

```bash
./git_story.py README.md --diff --limit 5
```

## Example Output

```
================================================================================
📖  STORY OF: src/components/Button.tsx
================================================================================

📊 SUMMARY
   Total Changes: 12
   Total Lines Added: +234
   Total Lines Removed: -89
   Unique Contributors: 3
   Top Contributor: Jane Doe (7 commits)

--------------------------------------------------------------------------------

📅 TIMELINE (12 commits)

✨  [1/12] 6 months ago
   Author: John Smith
   Message: "feat: create button component"
   Changes: +45 lines
   Commit: a1b2c3d4

📝  [2/12] 5 months ago
   Author: Jane Doe
   Message: "style: improve button styling"
   Changes: +23 -12 lines
   Commit: e5f6g7h8

🔧  [3/12] 4 months ago
   Author: Jane Doe
   Message: "refactor: extract button variants"
   Changes: +67 -34 lines
   Commit: i9j0k1l2

...
```

## Requirements

- Python 3.6 or higher
- Git installed and available in PATH
- Must be run from within a git repository

## How It Works

Git Story uses the following git commands to gather information:

1. `git log --follow` - Traces file history (even through renames)
2. `git show --numstat` - Gets line additions/deletions
3. `git show --color` - Retrieves code diffs (when requested)

All data is parsed and presented in a user-friendly format.

## Options

```
usage: git_story.py [-h] [--diff] [--limit LIMIT] [--version] filepath

positional arguments:
  filepath              Path to the file you want to see the story of

optional arguments:
  -h, --help            show this help message and exit
  --diff, -d            Show code diffs for each commit
  --limit LIMIT, -l LIMIT
                        Limit the number of commits to show
  --version, -v         show program's version number and exit
```

## Use Cases

### 1. Code Review Context
```bash
# Before reviewing changes to auth.js
git-story src/auth.js --limit 20
```

### 2. Bug Investigation
```bash
# Find when a bug might have been introduced
git-story src/buggy-file.js --diff
```

### 3. Understanding Legacy Code
```bash
# See how the code evolved
git-story legacy/old-module.js
```

### 4. Team Onboarding
```bash
# Show new team members file history
git-story core/main.py
```

## Future Enhancements

Potential features to add:
- [ ] Interactive mode to browse commits
- [ ] Export to HTML/Markdown
- [ ] Compare two files side-by-side
- [ ] Find when specific lines were added
- [ ] Show related files that changed together
- [ ] Integration with GitHub/GitLab for PR context

## Contributing

This is a learning/portfolio project. Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Use it in your own projects

## License

MIT License - Feel free to use this however you'd like!

## Why This Project?

Built as a portfolio piece to demonstrate:
- Deep understanding of git internals
- Python CLI development skills
- Clean, readable code
- Practical tool development
- Good documentation practices

---

Made with ❤️ for developers who love understanding their code's history
