# 1. Clone the project (only first time)
# git clone <repo-url>
# cd <repo-folder>
#
# 🔹 2. Switch to your given branch
# git checkout <your-branch-name>
#
#
# 👉 Example:
#
# git checkout feature/cart-tests
#
# 🔹 3. Pull latest changes from remote (keep your branch updated)
# git pull origin <your-branch-name>
#
#
# If you are working on a feature branch but want the latest main/master changes:
#
# git fetch origin
# git rebase origin/main     # preferred (keeps history clean)
# # or
# git merge origin/main      # merge main into your branch
#
# 🔹 4. Do your work (create/modify automation scripts)
#
# 👉 Add Selenium/Pytest scripts in your project repo.
#
# 🔹 5. Stage your changes
# git add <file1> <file2>   # add specific files
# git add .                 # add all modified/new files
#
# 🔹 6. Commit your changes
# git commit -m "Added test cases for homepage and PLP page"
#
# 🔹 7. Pull latest before pushing (avoid conflicts)
# git pull origin <your-branch-name> --rebase
#
#
# (so you don’t overwrite teammates’ work)
#
# 🔹 8. Push your changes to remote branch
# git push origin <your-branch-name>
#
# 🔹 9. Raise a Pull Request (PR)
#
# Go to GitHub/GitLab/Bitbucket UI
#
# Create PR from your branch → target branch (usually main or develop)
#
# ✅ Summary of daily Git commands for your workflow
#
# git clone <repo-url>                  # first time only
# git checkout <branch-name>            # switch to your branch
# git pull origin <branch-name>         # get latest changes
# git add .                             # stage changes
# git commit -m "Your message"          # commit
# git pull origin <branch-name> --rebase  # sync before push
# git push origin <branch-name>         # push changes