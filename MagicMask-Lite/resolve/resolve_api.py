"""
DaVinci Resolve API Connection Module for MagicMask-Lite.

This module provides a clean interface to connect to DaVinci Resolve
using the official DaVinciResolveScript module on Windows.
"""

import sys
import os


def connect_to_resolve():
    """
    Connect to DaVinci Resolve using the official scripting module.
    
    Returns:
        resolve: The DaVinci Resolve module object if successful.
        None: If connection fails.
    
    Raises:
        ImportError: If the DaVinciResolveScript module cannot be found.
    """
    # Define the standard Resolve scripting path for Windows
    resolve_script_path = r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules"
    
    # Check if we're running inside Resolve (module already available)
    try:
        import DaVinciResolveScript as davinci_script
        return davinci_script
    except ImportError:
        pass
    
    # Check if the path exists and add it to sys.path
    if os.path.exists(resolve_script_path):
        if resolve_script_path not in sys.path:
            sys.path.insert(0, resolve_script_path)
        
        try:
            import DaVinciResolveScript as davinci_script
            return davinci_script
        except ImportError as e:
            print(f"Error importing DaVinciResolveScript: {e}")
            return None
    else:
        print(f"Error: DaVinci Resolve scripting module not found at:")
        print(f"  {resolve_script_path}")
        print("Please ensure DaVinci Resolve is installed correctly.")
        return None


def get_resolve_instance():
    """
    Get a Resolve instance using the official scriptapp method.
    
    Returns:
        resolve_instance: The Resolve application object if successful.
        None: If instantiation fails.
    """
    davinci_script = connect_to_resolve()
    
    if davinci_script is None:
        return None
    
    try:
        # Use the official DaVinci Resolve scripting API method
        resolve = davinci_script.scriptapp("Resolve")
        return resolve
    except Exception as e:
        print(f"Error creating Resolve instance: {e}")
        return None