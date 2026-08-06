"""
MagicMask-Lite - DaVinci Resolve Utility Script

This script is designed to be placed in:
DaVinci Resolve → Workspace → Scripts → Utility

It connects to the DaVinci Resolve API and verifies the connection.
"""

import sys
import os

# Handle missing __file__ safely (can occur in some Resolve environments)
try:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
except NameError:
    # __file__ is not defined, assume running from Resolve's script directory
    pass

from resolve import resolve_api


def main():
    """Main entry point for the MagicMask-Lite utility script."""
    print("=" * 50)
    print("MagicMask-Lite - DaVinci Resolve Connection Test")
    print("=" * 50)
    
    # Attempt to connect to Resolve
    davinci_script = resolve_api.connect_to_resolve()
    
    if davinci_script is None:
        print("\n[FAILED] Could not connect to DaVinci Resolve.")
        print("Please ensure:")
        print("  1. DaVinci Resolve is installed.")
        print("  2. You are running this script from within Resolve.")
        return False
    
    print("\n[SUCCESS] Connected to DaVinciResolveScript module.")
    
    # Get the Resolve instance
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