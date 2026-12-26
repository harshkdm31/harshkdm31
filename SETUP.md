# Setting up your GitHub profile README (Nordic Frost)

About 10 minutes. You need a GitHub account (`harshkdm31`) and this folder unzipped.

---

## What's in this folder

| Path | What it is |
|---|---|
| `README.md` | The page itself. GitHub shows this on your profile. |
| `assets/` | All the artwork (SVG images) the README displays. |
| `scripts/build_assets.py` | Rebuilds the static artwork: banner, identity, stack, project cards, footer. **All text lives in its CONTENT block.** |
| `scripts/generate_stats.py` | Draws the live panels (top stat cards, telemetry, 30-day chart, 3D contribution terrain) from your real GitHub data. |
| `scripts/theme.py` | The Nordic Frost colour palette and shared drawing helpers. |
| `.github/workflows/update-stats.yml` | Runs `generate_stats.py` every 6 hours. |
| `.github/workflows/snake.yml` | Builds the contribution snake every 12 hours. |

---

## Step 1: Create the special profile repository

1. Go to <https://github.com/new>.
2. **Repository name:** `harshkdm31`. It must match your username exactly. GitHub will say *"You found a secret!"*, which confirms it.
3. Set it to **Public**.
4. Leave "Add a README" **unchecked**, because you're uploading your own.
5. Click **Create repository**.

## Step 2: Upload the files

### Option A: in the browser (easiest)
1. On the new repo page, click **uploading an existing file**.
2. Open the unzipped `harshkdm31` folder and select **everything inside it**: `README.md`, `SETUP.md`, the `assets` folder, the `scripts` folder and the `.github` folder. Drag them all into the upload area.
   - The `.github` folder is **hidden** by default:
     - **Windows:** File Explorer → View → Show → *Hidden items*.
     - **macOS:** in Finder press `Cmd + Shift + .` to show hidden files.
   - If the upload ignores the `.github` folder, create the workflow files by hand instead: in the repo click **Add file → Create new file**, type `.github/workflows/update-stats.yml` as the name, paste in that file's contents and commit. Repeat for `.github/workflows/snake.yml`.
3. Commit message: `Add profile README`. Then click **Commit changes**.

### Option B: with git
```bash
cd path/to/unzipped/harshkdm31
git init
git add .
git commit -m "Add profile README"
git branch -M main
git remote add origin https://github.com/harshkdm31/harshkdm31.git
git push -u origin main
```

Check: the repo should now show `.github`, `assets`, `scripts`, `README.md` and `SETUP.md`.

## Step 3: Let the workflows save their results

1. In the repo: **Settings → Actions → General**.
2. Under **Workflow permissions**, select **Read and write permissions** and click **Save**.

Without this, the workflows can't commit the updated stats.

## Step 4: Run both workflows once

1. Open the **Actions** tab. If GitHub asks, click **I understand my workflows, go ahead and enable them**.
2. Click **Refresh development telemetry** → **Run workflow** → **Run workflow**. Wait for the green tick (under a minute).
3. Click **Contribution grid snake** → **Run workflow** → **Run workflow**. Wait for the green tick.

After this:
- The stat cards, telemetry panel, 30-day chart and 3D terrain show your real numbers instead of "syncing".
- An `output` branch appears that holds the snake animation.
- Both workflows then run on their own: stats every 6 hours, the snake every 12 hours.

## Step 5: Fill in your real links

Open `README.md` on GitHub, click the ✏️ pencil to edit, and replace:

| Find | Replace with |
|---|---|
| `YOUR-LINKEDIN` | the part of your LinkedIn URL after `/in/`, e.g. `harsh-kadam-123` |
| `harshkdm31/ARGUS` | your actual ARGUS repo name |
| `harshkdm31/GenoScript-PGx` | your actual GenoScript repo name |
| `harshkdm31/MOEA-Scheduling` | your actual MOEA repo name |
| `harshkdm31/SENTRY` | your actual SENTRY repo name |

Commit. That's it: visit `https://github.com/harshkdm31` to see your profile.

---

## Optional: count private contributions too

By default only public activity is counted. To include private repos:
1. Go to GitHub → **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic)**.
2. Tick the **`read:user`** scope (add **`repo`** too if you want private repo languages), set an expiry and generate it. Copy the token.
3. In the `harshkdm31` repo: **Settings → Secrets and variables → Actions → New repository secret**. Name it `STATS_TOKEN` and paste the token as the value.
4. Re-run **Refresh development telemetry**.

## Changing text, projects or colours later

You need Python 3 installed. No extra packages are needed.

1. Edit the **CONTENT** block at the top of `scripts/build_assets.py`. That's where your role line, taglines, identity rows, research domains, status labels, stack chips, core languages, project cards and footer text all live. Colours are in `scripts/theme.py`.
2. Rebuild the images:
   ```bash
   python scripts/build_assets.py
   ```
3. Commit and push the changed `assets/` files, or upload them through the browser.

To add a fifth project card: add an entry to `BUILDS` in `build_assets.py`, rebuild, then add one more `<a><img src="./assets/card-NAME.svg" …></a>` line in the *Selected Builds* section of `README.md`.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| Stat cards say "syncing" / chart says "awaiting first sync" | Run **Refresh development telemetry** (Step 4). Check Step 3 if it fails. |
| Snake image is broken | Run **Contribution grid snake** once; it creates the `output` branch the image loads from. |
| A workflow fails with "Permission denied" / 403 on push | Step 3 wasn't saved. Set **Read and write permissions** and re-run. |
| Changes don't show on the profile | GitHub caches images for a few minutes. Wait, then hard-refresh (`Ctrl + Shift + R` / `Cmd + Shift + R`). |
| Workflows stopped running after a while | GitHub pauses scheduled workflows in repos with no activity for 60 days. Open the Actions tab and re-enable them, or make any commit. |
| Profile doesn't show the README at all | The repo name must be exactly `harshkdm31`, it must be **public**, and `README.md` must be at the top level (not inside another folder). |
