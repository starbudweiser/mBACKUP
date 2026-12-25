# mBACKUP: user guide

Version 1.1.3 · macOS 15 or later (Apple Silicon) · DESKTOP MAC TOOLKIT

mBACKUP copies your folders at the times you choose, as a mirror or as zip archives. It lives in the menu bar. It speaks English, French, Spanish and Italian and follows your Mac's language.

## Install

1. Download the [latest notarized release](https://github.com/starbudweiser/mBACKUP/releases/latest).
2. Unzip it and move `mBACKUP.app` to your Applications folder.
3. Open the app. Its icon appears in the menu bar. On first launch it registers to open at login.

From the menu you can run one task or all of them, open the window or the settings, and quit. While a backup runs, the icon turns orange and spins.

![Main window](img/principale-en.png)

## Create a task

1. Click **New task** and name it.
2. Pick **Mirror copy** or **Zip archives**.
3. Choose the source and destination with **Choose…**
4. Tick the days and set the time (every day at 3 am by default).
5. Click **SIMULATE** before the first run.

**Delete task** removes it from mBACKUP and leaves your files and their copies alone.

## Mirror copy

| Option | Effect |
| --- | --- |
| Mirror: delete at the destination… | Deletes what no longer exists at the source. On by default. |
| Skip invisible files | Leaves out names that start with a dot. |
| Administrator rights | For files owned by other users. The password is entered in Settings. |
| Keep versioned copies | Moves replaced or deleted files to a dated folder (1 to 100 versions, 10 by default). |
| Exclusions | rsync patterns, one per line: `.DS_Store`, `node_modules/`, `*.tmp`. |
| Second destination | The same source is also copied elsewhere. Each destination is processed even if the other one fails. |
| Mount this volume if it is missing | Mounts the external disk or SMB share when the task starts. |

### What the mirror deletes

- Files that are gone from the source.
- Files matching an exclusion, or invisible files when they are skipped, if they are already at the destination.
- Deletions happen before the copy, even when read errors occur.
- A file that is newer at the destination than at the source is kept and not overwritten.

Give each task its own destination folder, and simulate after any change to the source or exclusions.

### Versioned copies

Old files go to `mBACKUP versions/<task name>/<date>`, next to the destination. **Show versions** opens that folder. Pick a folder on the disk as destination rather than its root, so that this neighbouring folder stays on the same disk.

## Zip archives

![Archive task](img/archives-en.png)

- One zip per visible subfolder of the source, or a single zip of the whole folder.
- You can limit archiving to chosen subfolders.
- Exclusions by name (`*` and `?` wildcards); a button adds the development filters.
- A zip is rebuilt only if the content changed. The old one stays until the new one is fully copied.
- If a subfolder disappears from the source, its zip stays at the destination.

## Simulate, run, schedule

**SIMULATE** lists what would be created, updated and deleted without modifying any file. **RUN** performs the task. Tasks run one at a time, and **STOP** interrupts the running one or takes it out of the queue.

![Simulation](img/simulation-en.png)

A task starts on the chosen days and time as long as mBACKUP is open. With **Catch up a missed run**, it starts as soon as possible if the Mac was off or the disk missing. A missing volume is then retried every 10 minutes. Quitting the app stops the running backup; a scheduled task with catch-up on runs again at the next launch.

## Restoring

The copy is made of ordinary files: take them back with the Finder. The app has no restore function. It encrypts neither copies nor zips.

## Settings

![Settings](img/reglages-en.png)

- **Open at login**: needed for schedules.
- **Notify errors only**: on by default. Off, scheduled successes are notified too.
- **Administrator password**: tested with sudo, then stored in the Keychain.
- **Updates**: daily check on GitHub, signature verified, installed only when no backup runs.

If protected folders fail (iCloud Drive, Library), grant mBACKUP Full Disk Access in System Settings, Privacy and Security.

## Troubleshooting

| Status | Meaning |
| --- | --- |
| Succeeded | Everything went well. |
| With warnings | Partial transfer, or files vanished during the copy. |
| Failed | rsync or zip reported an error. |
| Skipped | Missing volume or folder, missing password, busy destination or stop requested. |

**Open log** shows the details. The 150 most recent logs are kept in `~/Library/Application Support/mBACKUP/Logs`.

## License and support

MIT License, no warranty. rsync 3.2.3 (GNU GPL v3) is bundled unmodified. Inspired by Get Backup Pro, not affiliated with BeLight Software. Problems: [GitHub Issues](https://github.com/starbudweiser/mBACKUP/issues). Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
