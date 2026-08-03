# Create a tarball with files from the repository (ignore files listed in .gitignore)
git ls-files --cached --others --exclude-standard -z | tar czf /tmp/repo.tgz --null -T -

# Upload files to colab (assumes a session has been created)
colab upload /tmp/repo.tgz /content/repo.tgz

# Extract files within Colab's VM and add repo to sys.path
colab exec -f scripts/setup.py
