# Git: commit and push (maintainers)

After editing files locally:

```bash
cd Collection_projets_queuing_theory
git status
git add -A
git commit -m "Describe your change briefly"
git push origin main
```

If `origin` is not set:

```bash
git remote add origin https://github.com/zzyAlasace/Collection_projets_queuing_theory.git
git push -u origin main
```

Use a **Personal Access Token** (HTTPS) or **SSH keys**; GitHub does not accept account passwords for `git push`.

If the remote already has commits you changed history on, you may need `git pull --rebase origin main` before pushing, or coordinate with your instructor before using `git push --force`.
