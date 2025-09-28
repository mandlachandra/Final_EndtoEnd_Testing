# Why Merge Conflicts Happen?
#
# A merge conflict happens when:
#
# You and someone else edited the same line in a file.
#
# Or you deleted a file that someone else modified.
#
# Or two branches have changes in the same file that Git can’t automatically merge.
#
# 🔹 Steps to Resolve Merge Conflicts
# 1. Pull the Latest Code
#
# First, update your local branch:
#
# git pull origin <branch-name>
#
#
# 👉 If there are conflicts, Git will pause and show merge conflict markers in the files.
#
# 2. Open the Conflict File
#
# Inside the file, you’ll see something like:
#
# <<<<<<< HEAD
# print("This is my change")
# =======
# print("This is teammate's change")
# >>>>>>> origin/main
#
#
# <<<<<<< HEAD → your changes
#
# ======= → separator
#
# >>>>>>> branch → incoming changes from remote
#
# 3. Manually Resolve Conflict
#
# Edit the file and decide which code to keep.
# For example:
#
# print("This is my change + teammate's change combined")
#
# 4. Mark File as Resolved
#
# After fixing conflicts:
#
# git add <file-name>
#
# 5. Commit the Merge
# git commit -m "Resolved merge conflict in <file-name>"
#
# 6. Push the Changes
# git push origin <branch-name>
#
# 🔹 Alternative Approaches
# If you want to rebase instead of merge (preferred for clean history):
# git pull --rebase origin <branch-name>
#
#
# If conflict → fix manually →
#
# git add <file>
# git rebase --continue
#
# If you want to abort the merge/rebase:
# git merge --abort
# # or
# git rebase --abort
#
# 🔹 Best Practices to Avoid Merge Conflicts
#
# Always pull latest before starting new work:
#
# git pull origin <branch>
# 
#
# Work on feature branches, not directly on main.
#
# Commit small changes often (easier to resolve).
#
# Communicate with teammates if working on same file.
#
# ✅ Summary Workflow if Conflict Happens
#
# git pull origin <branch>
# # Conflict appears
# # Open file → manually fix conflict markers
# git add <file>
# git commit -m "Resolved conflict"
# git push origin <branch>
