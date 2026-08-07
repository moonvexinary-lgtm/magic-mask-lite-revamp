"""
MagicMask-Lite - DaVinci Resolve Utility Script

This is the MAIN script that runs when launched from the launcher.
It connects to the DaVinci Resolve API and verifies the connection.

DO NOT place this file directly in the Utility folder.
Instead, use MagicMaskLite_Launcher.py as the entry point.
"""

import sys
import os


def main():
    """Main entry point for the MagicMask-Lite utility script."""
    print("=" * 50)
    print("MagicMask-Lite - DaVinci Resolve Connection Test")
    print("=" * 50)
    
    # Import resolve_api (should already be available via launcher)
    try:
        from resolve import resolve_api
    except ImportError as e:
        print(f"\n[ERROR] Cannot import resolve.resolve_api: {e}")
        return False
    
    # Attempt to connect to Resolve using DaVinciResolveScript
    davinci_script = resolve_api.connect_to_resolve()
    
    if davinci_script is None:
        print("\n[FAILED] Could not connect to DaVinci Resolve.")
        print("Please ensure:")
        print("  1. DaVinci Resolve is installed.")
        print("  2. You are running this script from within Resolve.")
        return False
    
    print("\n[SUCCESS] Connected to DaVinciResolveScript module.")
    
    # Get the Resolve instance using scriptapp("Resolve")
    resolve = resolve_api.get_resolve_instance()
    
    if resolve is None:
        print("\n[FAILED] Could not create Resolve instance.")
        return False
    
    print("[SUCCESS] Resolve instance created.")
    
    # Get the current project
    try:
        project_manager = resolve.GetProjectManager()
        current_project = project_manager.GetCurrentProject()
        
        if current_project:
            project_name = current_project.GetName()
            print(f"\n[INFO] Current Project: {project_name}")
        else:
            print("\n[INFO] No project is currently open.")
    except Exception as e:
        print(f"\n[WARNING] Could not retrieve project information: {e}")
    
    print("\n" + "=" * 50)
    print("Connection test complete.")
    print("=" * 50)
    
    return True


if __name__ == "__main__":
    main()