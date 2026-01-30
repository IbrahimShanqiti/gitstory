#!/usr/bin/env python3
"""
Git Story - File Evolution Viewer
Shows the complete history and evolution of any file in a git repository

TODO: Maybe add color support later if I have time
"""

import subprocess
import sys
import argparse
from datetime import datetime
from typing import List, Dict, Optional
import re


class GitStory:
    def __init__(self, filepath, show_diffs=False, max_commits=None):
        self.filepath = filepath
        self.show_diffs = show_diffs
        self.max_commits = max_commits
        self.commits = []
    
    def is_git_repo(self):
        """Check if current directory is a git repository"""
        try:
            result = subprocess.run(
                ["git", "rev-parse", "--git-dir"],
                check=True,
                capture_output=True,
                text=True
            )
            return True
        except subprocess.CalledProcessError:
            return False
    
    def file_exists_in_git(self):
        """Check if file exists in git history"""
        try:
            subprocess.run(
                ["git", "log", "--all", "--", self.filepath],
                check=True,
                capture_output=True,
                text=True
            )
            return True
        except subprocess.CalledProcessError:
            return False
    
    def get_file_history(self):
        """Get all commits that modified the file"""
        try:
            # using pipe separator because it's unlikely to appear in commit messages
            cmd = ["git", "log", "--follow", "--format=%H|%an|%ae|%ad|%s", 
                   "--date=relative", "--", self.filepath]
            
            # limit commits if specified
            if self.max_commits:
                cmd.insert(2, f"-{self.max_commits}")
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            commits = []
            lines = result.stdout.strip().split('\n')
            
            for line in lines:
                if not line:
                    continue
                    
                parts = line.split('|')
                if len(parts) == 5:
                    hash, author, email, date, msg = parts
                    
                    # get the stats for each commit (additions/deletions)
                    stats = self.get_commit_stats(hash)
                    
                    commits.append({
                        'hash': hash,
                        'author': author,
                        'email': email,
                        'date': date,
                        'message': msg,
                        'additions': stats['additions'],
                        'deletions': stats['deletions']
                    })
            
            return commits
            
        except subprocess.CalledProcessError as e:
            print("Error getting file history:", e)
            return []
    
    def get_commit_stats(self, commit_hash):
        """Get additions/deletions for a specific commit"""
        try:
            cmd = ["git", "show", "--numstat", "--format=", commit_hash, "--", self.filepath]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            # numstat format is: additions<tab>deletions<tab>filename
            # binary files show up as "-" for both values
            for line in result.stdout.strip().split('\n'):
                if line and '\t' in line:
                    parts = line.split('\t')
                    if len(parts) >= 2:
                        adds = parts[0] if parts[0] != '-' else '0'
                        dels = parts[1] if parts[1] != '-' else '0'
                        
                        # convert to int, default to 0 if it fails
                        try:
                            return {'additions': int(adds), 'deletions': int(dels)}
                        except ValueError:
                            return {'additions': 0, 'deletions': 0}
            
            return {'additions': 0, 'deletions': 0}
            
        except subprocess.CalledProcessError:
            # if something goes wrong, just return zeros
            return {'additions': 0, 'deletions': 0}
    
    def get_commit_diff(self, commit_hash):
        """Get the actual diff for a specific commit"""
        try:
            cmd = ["git", "show", "--color=always", "--format=", commit_hash, "--", self.filepath]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return result.stdout
        except subprocess.CalledProcessError:
            return "Unable to retrieve diff"
    
    def get_file_summary(self):
        """Calculate summary statistics for the file"""
        if not self.commits:
            return {}
        
        total_changes = len(self.commits)
        total_adds = sum([c['additions'] for c in self.commits])
        total_dels = sum([c['deletions'] for c in self.commits])
        
        # count how many commits each author made
        author_counts = {}
        for commit in self.commits:
            name = commit['author']
            if name in author_counts:
                author_counts[name] += 1
            else:
                author_counts[name] = 1
        
        # find the author with the most commits
        top_author = max(author_counts.items(), key=lambda x: x[1])
        
        return {
            'total_changes': total_changes,
            'total_additions': total_adds,
            'total_deletions': total_dels,
            'top_author': top_author[0],
            'top_author_count': top_author[1],
            'unique_authors': len(author_counts)
        }
    
    def print_story(self):
        """Print the file's story to console"""
        # header
        print("\n" + "="*80)
        print("📖  STORY OF: {}".format(self.filepath))
        print("="*80 + "\n")
        
        self.commits = self.get_file_history()
        
        if not self.commits:
            print("❌ No history found for '{}'".format(self.filepath))
            return
        
        # print summary stats
        summary = self.get_file_summary()
        print("📊 SUMMARY")
        print("   Total Changes: {}".format(summary['total_changes']))
        print("   Total Lines Added: +{}".format(summary['total_additions']))
        print("   Total Lines Removed: -{}".format(summary['total_deletions']))
        print("   Unique Contributors: {}".format(summary['unique_authors']))
        print("   Top Contributor: {} ({} commits)".format(
            summary['top_author'], summary['top_author_count']))
        print("\n" + "-"*80 + "\n")
        
        # now print the timeline
        num_commits = len(self.commits)
        print("📅 TIMELINE ({} commits)\n".format(num_commits))
        
        for idx, commit in enumerate(self.commits, 1):
            # pick an emoji based on what kind of change it was
            adds = commit['additions']
            dels = commit['deletions']
            
            if adds > 0 and dels == 0:
                emoji = "✨"  # new stuff
            elif dels > adds:
                emoji = "🔥"  # mostly removing code
            elif adds > dels:
                emoji = "📝"  # mostly adding code
            else:
                emoji = "🔧"  # refactor or equal changes
            
            # print commit details
            print("{}  [{}/{}] {}".format(emoji, idx, num_commits, commit['date']))
            print("   Author: {}".format(commit['author']))
            print("   Message: \"{}\"".format(commit['message']))
            
            # show the line changes if there are any
            if adds > 0 or dels > 0:
                change_parts = []
                if adds > 0:
                    change_parts.append("+{}".format(adds))
                if dels > 0:
                    change_parts.append("-{}".format(dels))
                print("   Changes: {} lines".format(' '.join(change_parts)))
            
            print("   Commit: {}".format(commit['hash'][:8]))
            
            # optionally show the actual diff
            if self.show_diffs:
                print("\n   --- DIFF ---")
                diff_output = self.get_commit_diff(commit['hash'])
                for line in diff_output.split('\n'):
                    if line:
                        print("   " + line)
                print("   --- END DIFF ---")
            
            print()  # blank line between commits
        
        # footer with tips
        print("-"*80)
        print("💡 Tip: Use --diff to see code changes for each commit")
        print("💡 Tip: Use --limit N to show only the N most recent commits")
        print("="*80 + "\n")


def main():
    # set up argument parser
    parser = argparse.ArgumentParser(
        description="Git Story - View the evolution history of any file in your repository",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s src/app.js                    # Show history of app.js
  %(prog)s src/app.js --diff             # Show history with code diffs
  %(prog)s src/app.js --limit 10         # Show only last 10 commits
  %(prog)s README.md --diff --limit 5    # Last 5 commits with diffs
        """
    )
    
    parser.add_argument('filepath', help='Path to the file you want to see the story of')
    
    parser.add_argument('--diff', '-d', action='store_true',
                       help='Show code diffs for each commit')
    
    parser.add_argument('--limit', '-l', type=int,
                       help='Limit the number of commits to show')
    
    parser.add_argument('--version', '-v', action='version',
                       version='%(prog)s 1.0.0')
    
    args = parser.parse_args()
    
    # create the story object
    story = GitStory(args.filepath, 
                     show_diffs=args.diff, 
                     max_commits=args.limit)
    
    # make sure we're actually in a git repo
    if not story.is_git_repo():
        print("❌ Error: Not a git repository")
        print("   Please run this command from within a git repository")
        sys.exit(1)
    
    # show the story!
    story.print_story()


if __name__ == "__main__":
    main()
