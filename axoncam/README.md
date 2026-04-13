# AxonCam 🎥
**Always-on PC body cam recorder — inspired by Axon body cameras**

---

## What It Does

AxonCam runs silently in the background, **always recording your screen to RAM** (never to disk until you trigger it). When something happens you want to capture:

1. **Press your trigger key once** → starts saving from **2 minutes ago** + keeps recording
2. **Press your trigger key again** → stops and exports the clip as an `.mp4`

Your clips are stamped with a **yellow watermark** (like real Axon cameras) showing:
```
USERNAME    2025-01-15  14:32:07
```

---

## Quick Start (for end users)

1. **Double-click `AxonCam.exe`**
2. Complete the **3-step onboarding** (username, keybind, save folder)
3. AxonCam minimises to your system tray and starts buffering
4. Press your trigger key when you need to capture something!

---

## Building the .exe (for distributors)

### Requirements
- Windows 10/11
- Python 3.10 or newer (from [python.org](https://python.org))

### Steps
```
1. Extract this folder anywhere
2. Double-click BUILD_WINDOWS.bat
3. Wait ~2 minutes for the build to complete
4. Find AxonCam.exe in src/dist/
5. Share that single .exe file — no installer needed!
```

---

## Settings

Click the **⚙** button or right-click the tray icon → Settings to change:

| Setting | Description |
|---------|-------------|
| **Username** | Shown in the watermark on every clip |
| **Trigger Keybind** | Key to start/stop recording (default: F9) |
| **Buffer Duration** | How far back to save (1, 2, 3, or 5 minutes) |
| **Quality** | Low (10fps), Medium (15fps), High (24fps) |
| **Save Location** | Where .mp4 files are written |
| **Minimize to Tray** | Keep running in background when window is closed |

---

## Keybind Examples

| Format | Example |
|--------|---------|
| Single function key | `F9` |
| Modifier combo | `ctrl+shift+r` |
| Alt combo | `alt+F10` |

---

## Clip File Format

Clips are saved as:
```
AxonCam_USERNAME_YYYYMMDD_HHMMSS.mp4
```
Example: `AxonCam_JohnDoe_20250115_143207.mp4`

---

## System Requirements

- Windows 10 or Windows 11
- ~200MB RAM (for the 2-minute frame buffer at 1080p)
- Any screen resolution (auto-detected)

---

## Privacy

- **Nothing is sent anywhere** — all recording is local
- Frames are held in RAM only until you trigger a save
- No cloud sync, no analytics, no network connections

---

## Troubleshooting

**AxonCam won't start / shows an error**
- Make sure you're on Windows 10/11
- Try running as Administrator if keybind doesn't work

**Keybind not responding**
- Some applications capture global hotkeys — try a different keybind
- Run AxonCam as Administrator for system-wide keybind support

**Clip is choppy / low framerate**
- Lower the quality setting to Medium or Low
- Close other intensive applications

**Can't find my clips**
- Open Settings → click "Open Output Folder ↗"
- Default location: `%USERPROFILE%\Videos\AxonCam\`
