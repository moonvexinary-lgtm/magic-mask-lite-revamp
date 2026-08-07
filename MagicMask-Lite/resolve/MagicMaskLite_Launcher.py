"""
MagicMask-Lite Launcher for DaVinci Resolve

=============================================================================
INSTALLATION INSTRUCTIONS:
=============================================================================

COPY THIS FILE TO:

  C:/Users/[YourUsername]/AppData/Roaming/Blackmagic Design/DaVinci Resolve/Support/Fusion/Scripts/Utility/MagicMaskLite.py

DO NOT copy the main MagicMaskLite.py - only this launcher!

This launcher will:
1. Find your MagicMask-Lite project root (where resolve/__init__.py exists)
2. Add it to Python's sys.path
3. Import and run the actual MagicMaskLite.py from your project folder

=============================================================================
CONFIGURATION:
=============================================================================

Update MAGICMASK_LITE_ROOT below to point to where your project lives.
Default example: C:/Users/augus/MagicMask-Lite

If you move your project, update this path!
"""

import sys
import os

# =============================================================================
# CONFIGURATION - UPDATE THIS PATH TO YOUR PROJECT ROOT
# =============================================================================

# Primary path using dynamic user home directory (works for any username)
MAGICMASK_LITE_ROOT = os.path.expanduser(r"~\MagicMask-Lite")

# Alternative common locations (will be checked if primary fails)
FALLBACK_PATHS = [
    os.path.expanduser(r"~\Documents\MagicMask-Lite"),
    r"C:\MagicMask-Lite",
    os.path.join(os.environ.get('USERPROFILE', ''), 'MagicMask-Lite'),
]

# =============================================================================
# LAUNCHER CODE
# =============================================================================


def get_script_location():
    """Get the current script's directory (this launcher's location)."""
    try:
        return os.path.dirname(os.path.abspath(__file__))
    except NameError:
        return None


def validate_project_root(root_path):
    """
    Verify the project root contains the expected structure.
    
    Args:
        root_path: Path to validate as the project root.
    
    Returns:
        bool: True if valid project root, False otherwise.
    """
    if not root_path or not os.path.exists(root_path):
        return False
    
    resolve_folder = os.path.join(root_path, "resolve")
    init_file = os.path.join(resolve_folder, "__init__.py")
    main_script = os.path.join(resolve_folder, "MagicMaskLite.py")
    
    return os.path.exists(init_file) and os.path.exists(main_script)


def find_project_root_fallback(launcher_dir):
    """
    Try to find project root using various strategies.
    Used if the configured path doesn't work.
    
    Args:
        launcher_dir: Directory where the launcher script is located.
    
    Returns:
        str: Project root path if found, None otherwise.
    """
    # Strategy 1: Search parent directories
    search_dir = launcher_dir
    max_depth = 10
    depth = 0
    
    while depth < max_depth:
        resolve_folder = os.path.join(search_dir, "resolve")
        init_file = os.path.join(resolve_folder, "__init__.py")
        
        if os.path.exists(init_file):
            return search_dir
        
        parent = os.path.dirname(search_dir)
        if parent == search_dir:
            break
        
        search_dir = parent
        depth += 1
    
    # Strategy 2: Common installation paths (using dynamic paths)
    fallback_paths = [
        os.path.expanduser(r"~\MagicMask-Lite"),
        os.path.expanduser(r"~\Documents\MagicMask-Lite"),
        r"C:\MagicMask-Lite",
        os.path.join(os.environ.get('USERPROFILE', ''), 'MagicMask-Lite'),
    ]
    
    for path in fallback_paths:
        if validate_project_root(path):
            return path
    
    return None


# -----------------------------------------------------------------------------
# DEBUG OUTPUT
# -----------------------------------------------------------------------------

launcher_dir = get_script_location()
print(f"\n{'='*60}")
print("MagicMask-Lite Launcher")
print(f"{'='*60}")
print(f"[DEBUG] Launcher location: {launcher_dir}")
print(f"[DEBUG] Configured project root: {MAGICMASK_LITE_ROOT}")

# Validate and use configured path, or find alternative
project_root = MAGICMASK_LITE_ROOT if validate_project_root(MAGICMASK_LITE_ROOT) else None

if not project_root:
    print("[DEBUG] Configured path invalid, searching for project root...")
    project_root = find_project_root_fallback(launcher_dir)

print(f"[DEBUG] Final project root: {project_root}")

if not project_root:
    print("\n[ERROR] Could not find MagicMask-Lite project root!")
    print("Please edit this file and update MAGICMASK_LITE_ROOT to point to:")
    print("  The folder containing: resolve/__init__.py")
    print("\nSearched paths:")
    print(f"  1. Configured: {MAGICMASK_LITE_ROOT}")
    for i, fallback in enumerate(FALLBACK_PATHS, 2):
        print(f"  {i}. Fallback: {fallback}")
    print(f"  + Parent directories from: {launcher_dir}")
    print(f"{'='*60}\n")
    sys.exit(1)

# Add project root to sys.path
if project_root not in sys.path:
    sys.path.insert(0, project_root)
    print(f"[DEBUG] Added project root to sys.path")

print(f"[DEBUG] sys.path (first 5 entries):")
for i, p in enumerate(sys.path[:5]):
    print(f"  [{i}] {p}")

# -----------------------------------------------------------------------------
# IMPORT AND RUN MAIN SCRIPT
# -----------------------------------------------------------------------------

try:
    from resolve import MagicMaskLite as main_module
    print("[DEBUG] Successfully imported resolve.MagicMaskLite")
except ImportError as e:
    print(f"[DEBUG] FAILED to import resolve.MagicMaskLite: {e}")
    print("\n[ERROR] Cannot import MagicMaskLite module.")
    print(f"Expected location: {os.path.join(project_root, 'resolve', 'MagicMaskLite.py')}")
    print(f"File exists: {os.path.exists(os.path.join(project_root, 'resolve', 'MagicMaskLite.py'))}")
    print(f"{'='*60}\n")
    sys.exit(1)

print(f"{'='*60}")
print("Launching MagicMask-Lite...")
print(f"{'='*60}\n")

# Run the main function from the actual script with crash handling
try:
    if hasattr(main_module, 'main'):
        main_module.main()
    else:
        print("[ERROR] No 'main()' function found in MagicMaskLite.py")
except Exception as e:
    print(f"\n[ERROR] MagicMask-Lite crashed:")
    print(f"  {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
