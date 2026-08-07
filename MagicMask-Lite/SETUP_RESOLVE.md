# DaVinci Resolve Script Connection Setup

## Problem Fixed

The error `ModuleNotFoundError: No module named 'resolve'` occurred because DaVinci Resolve didn't know where your MagicMask-Lite project root was located.

## Solution: Launcher Pattern

Instead of duplicating your entire project structure into Resolve's Utility folder, we use a **launcher pattern**:

### File Structure

```
MagicMask-Lite/                    ← Your project root (keep this anywhere)
├── resolve/
│   ├── MagicMaskLite.py           ← Main script (stays here)
│   ├── MagicMaskLite_Launcher.py  ← Launcher template (copy this)
│   ├── resolve_api.py             ← API connection logic
│   ├── media.py
│   └── __init__.py
├── ui/
├── core/
└── ...
```

## Installation Steps

### Step 1: Copy ONLY the Launcher

Copy this file to DaVinci Resolve's Utility Scripts folder:

**FROM:**
```
MagicMask-Lite/resolve/MagicMaskLite_Launcher.py
```

**TO:**
```
C:\Users\augus\AppData\Roaming\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Utility\MagicMaskLite.py
```

**Important:** Rename it to `MagicMaskLite.py` when you copy it!

### Step 2: Update the Project Path

Open the copied `MagicMaskLite.py` (the launcher) in a text editor and update this line:

```python
MAGICMASK_LITE_ROOT = r"C:\Users\augus\MagicMask-Lite"
```

Change it to match where your actual `MagicMask-Lite` folder is located.

### Step 3: Run from DaVinci Resolve

1. Open DaVinci Resolve
2. Go to: **Workspace → Scripts → Utility → MagicMaskLite**
3. The launcher will:
   - Find your project root
   - Add it to Python's sys.path
   - Import and run the real `MagicMaskLite.py` from your project folder

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│  DaVinci Resolve Utility Menu                                   │
│  └─ MagicMaskLite.py (LAUNCHER only - ~5KB)                     │
│      │                                                          │
│      ├─ 1. Detects its own location                             │
│      ├─ 2. Finds MagicMask-Lite project root                    │
│      ├─ 3. Adds project root to sys.path                        │
│      └─ 4. Imports resolve.MagicMaskLite                        │
│              │                                                  │
│              ▼                                                  │
│      ┌──────────────────────────────────────────────┐           │
│      │  C:\Users\augus\MagicMask-Lite\resolve\      │           │
│      │  ├── MagicMaskLite.py (MAIN script)          │           │
│      │  ├── resolve_api.py                          │           │
│      │  ├── media.py                                │           │
│      │  └── __init__.py                             │           │
│      └──────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────────┘
```

## What Each File Does

| File | Location | Purpose |
|------|----------|---------|
| `MagicMaskLite_Launcher.py` | `/workspace/MagicMask-Lite/resolve/` | Template for the launcher. Copy this to Resolve's Utility folder. |
| `MagicMaskLite.py` | `/workspace/MagicMask-Lite/resolve/` | **Main script** - contains the actual logic. Stays in your project. |
| `resolve_api.py` | `/workspace/MagicMask-Lite/resolve/` | Handles DaVinciResolveScript import and `scriptapp("Resolve")` call. |
| `__init__.py` | `/workspace/MagicMask-Lite/resolve/` | Makes `resolve` a proper Python package. |

## Debug Output

When you run the script, you'll see debug output like:

```
============================================================
MagicMask-Lite Launcher
============================================================
[DEBUG] Launcher location: C:\Users\augus\AppData\Roaming\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Utility
[DEBUG] Configured project root: C:\Users\augus\MagicMask-Lite
[DEBUG] Final project root: C:\Users\augus\MagicMask-Lite
[DEBUG] Added project root to sys.path
[DEBUG] sys.path (first 5 entries):
  [0] C:\Users\augus\MagicMask-Lite
  [1] C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Utility
  ...
[DEBUG] Successfully imported resolve.MagicMaskLite
============================================================
Launching MagicMask-Lite...
============================================================

==================================================
MagicMask-Lite - DaVinci Resolve Connection Test
==================================================

[SUCCESS] Connected to DaVinciResolveScript module.
[SUCCESS] Resolve instance created.

[INFO] Current Project: Your Project Name

==================================================
Connection test complete.
==================================================
```

## Testing the Resolve API Connection

To verify the connection works:

1. **Check DaVinciResolveScript import:**
   - Look for: `[DEBUG] Successfully imported resolve.MagicMaskLite`
   - If this fails, check that `MAGICMASK_LITE_ROOT` points to the correct folder

2. **Check Resolve connection:**
   - Look for: `[SUCCESS] Connected to DaVinciResolveScript module.`
   - If this fails, ensure you're running the script FROM WITHIN DaVinci Resolve

3. **Check Resolve instance:**
   - Look for: `[SUCCESS] Resolve instance created.`
   - This confirms `davinci_script.scriptapp("Resolve")` worked

4. **Check project access:**
   - Look for: `[INFO] Current Project: <name>`
   - This confirms you can access the current project

## Troubleshooting

### "Could not find MagicMask-Lite project root!"

**Solution:** Edit the launcher and update `MAGICMASK_LITE_ROOT` to the correct path.

### "No module named 'resolve'"

**Cause:** The launcher couldn't add your project to sys.path.

**Solution:** 
1. Verify `MAGICMASK_LITE_ROOT` is correct
2. Ensure `resolve/__init__.py` exists at that location
3. Check the debug output for the actual paths being searched

### "Could not connect to DaVinci Resolve"

**Cause:** You're running the script outside of DaVinci Resolve, or `DaVinciResolveScript.py` is missing.

**Solution:**
1. Make sure you run the script from **within** DaVinci Resolve
2. Verify `DaVinciResolveScript.py` exists at:
   `C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules\`

## Key Requirements Met

✅ Works when launched from Workspace → Scripts → Utility → MagicMaskLite  
✅ Clean project structure (no duplication)  
✅ Files stay in `/workspace/MagicMask-Lite/`  
✅ Uses official `DaVinciResolveScript.py`  
✅ Uses `davinci_script.scriptapp("Resolve")`  
✅ Proper debug logging for all connection steps  

## Next Steps

Once the connection test passes, you can:
1. Extend `MagicMaskLite.py` with your actual functionality
2. Import other modules from your project (`core`, `ai`, `backend`, etc.)
3. Build your GUI (when ready)

The launcher pattern means any changes you make to files in your project folder are immediately available—no need to re-copy anything!
