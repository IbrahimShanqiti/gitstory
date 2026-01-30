# Git Story - Usage Examples

## Quick Demo

To see Git Story in action, try running it on its own README file!

```bash
# Navigate to a git repository
cd /path/to/any/git/repo

# Run git-story on any file
./git_story.py README.md
```

## Real-World Scenarios

### 1. Understanding a Bug Fix

You found a bug in `auth.js` and want to see its history:

```bash
./git_story.py src/auth.js --limit 15
```

This shows you:
- Who worked on this file recently
- What changes were made
- When the bug might have been introduced

### 2. Code Review Preparation

Before reviewing a PR that modifies `database.py`:

```bash
./git_story.py backend/database.py --diff --limit 20
```

Get context on:
- Recent changes to this file
- Patterns in how it's been modified
- Who knows this code best

### 3. Onboarding New Team Members

Show how a core component evolved:

```bash
./git_story.py src/core/engine.js
```

Helps them understand:
- The file's evolution
- Key architectural decisions
- Who to ask questions

### 4. Finding When a Feature Was Added

Looking for when OAuth was added:

```bash
./git_story.py src/auth/oauth.js --diff
```

See:
- Original implementation commit
- Subsequent improvements
- Related refactors

### 5. Investigating Performance Issues

Check changes to a slow function:

```bash
./git_story.py utils/heavy-computation.py --limit 10
```

Discover:
- When performance degraded
- What optimizations were attempted
- Who might know about the issue

## Tips & Tricks

### Combine with Git Commands

```bash
# Find the file first
find . -name "*.js" -type f

# Then check its story
./git_story.py ./path/found/file.js
```

### Focus on Recent Changes

```bash
# Just last 5 commits
./git_story.py src/app.js --limit 5

# Recent changes with code
./git_story.py src/app.js --limit 5 --diff
```

### Create an Alias

Add to your `.bashrc` or `.zshrc`:

```bash
alias gs='python3 /path/to/git_story.py'
```

Then use:
```bash
gs src/app.js
gs README.md --diff
```

## Testing It Out

### Test on Git Story itself!

Since Git Story is in a git repo (or will be), you can test it on itself:

```bash
# Initialize git repo if not already
git init
git add .
git commit -m "Initial commit: Git Story tool"

# Make some changes
echo "# New feature" >> README.md
git add README.md
git commit -m "docs: update README with new feature"

# Now run git-story
./git_story.py README.md
```

### Test on the Tech Stack Priorities doc

```bash
cd /Users/ibrahimshanqiti/Documents/projects
./git-story/git_story.py tech-stack-priorities.md
```

## Expected Output Format

```
================================================================================
📖  STORY OF: src/example.js
================================================================================

📊 SUMMARY
   Total Changes: 8
   Total Lines Added: +156
   Total Lines Removed: -42
   Unique Contributors: 3
   Top Contributor: John Doe (5 commits)

--------------------------------------------------------------------------------

📅 TIMELINE (8 commits)

✨  [1/8] 3 months ago
   Author: John Doe
   Message: "feat: add user authentication"
   Changes: +45 lines
   Commit: a1b2c3d4

📝  [2/8] 2 months ago
   Author: Jane Smith
   Message: "refactor: improve auth flow"
   Changes: +23 -12 lines
   Commit: e5f6g7h8

[... more commits ...]
```

## Common Issues

### "Not a git repository"

Make sure you're running the command from within a git repository:

```bash
git status  # Check if you're in a git repo
cd /path/to/git/repo  # Navigate to one
./git_story.py file.js  # Try again
```

### "No history found"

The file might:
- Not exist in git history
- Be in `.gitignore`
- Not have been committed yet

Try:
```bash
git log -- your-file.js  # Check if git knows about it
```

### Permission Denied

Make the script executable:
```bash
chmod +x git_story.py
```

Or run with Python directly:
```bash
python3 git_story.py file.js
```
