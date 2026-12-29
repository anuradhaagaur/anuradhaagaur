# Publishing Guide — `anuradhaagaur/anuradhaagaur`

Your GitHub profile README repository does **not** yet exist on GitHub (and `gh` is not currently authenticated in this environment). Everything is ready to publish from this folder.

## One-Time Publish Steps

1. Authenticate GitHub CLI (or create the repo manually on github.com):
   ```bash
   gh auth login
   ```
2. Create the special profile repository `anuradhaagaur/anuradhaagaur` (public) and push:
   ```bash
   gh repo create anuradhaagaur/anuradhaagaur --public --source=. --remote=origin --push
   ```
   *(If you created the repo on GitHub's web UI instead:)*
   ```bash
   git remote add origin https://github.com/anuradhaagaur/anuradhaagaur.git
   git push -u origin main
   ```
3. Wait ~30 seconds for the **Generate Contribution Snake** workflow under the **Actions** tab to finish on your first push (or trigger it manually via **Actions → Generate Contribution Snake → Run workflow**). It will automatically create the `output` branch containing `github-contribution-grid-snake-dark.svg` and `github-contribution-grid-snake.svg`.
4. Confirm **Settings → Actions → General → Workflow permissions** is set to **Read and write permissions** if the workflow asks for write access.

## Regenerating Custom SVG Assets

All banners, dividers, section headers, project cards, social icons, and the footer are generated deterministically by Python:

```bash
python3 scripts/generate_assets.py
```

## Notes on Live Analytics Services

During verification, the default public instances of `github-readme-stats.vercel.app` (HTTP 503 `DEPLOYMENT_PAUSED`) and `github-profile-trophy.vercel.app` (HTTP 402 `DEPLOYMENT_DISABLED`) were offline. This README uses verified live mirrors:

- Stats & Languages: `github-readme-stats-fast.vercel.app`
- Contribution Streak: `streak-stats.demolab.com`
- Activity Graph: `github-readme-activity-graph.vercel.app`
- GitHub Trophies: `github-profile-trophy-eight.vercel.app`
- Typing Animation: `readme-typing-svg.demolab.com`
- Tech Icons: `skillicons.dev`

If any public mirror slows down or changes in the future, you can swap the hostname in `README.md` or self-host your own Vercel instance.
