#!/usr/bin/env python

"""
This file serves to return a DaVinci Resolve object.

Provides compatibility wrappers for MagicMask-Lite to connect to DaVinci Resolve
using the official scripting API.
"""

import sys
import os


def load_source(module_name, file_path):
    """Dynamically load a Python module from a file path."""
    if sys.version_info[0] >= 3 and sys.version_info[1] >= 5:
        import importlib.util

        module = None
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        if spec:
            module = importlib.util.module_from_spec(spec)
        if module:
            sys.modules[module_name] = module
            spec.loader.exec_module(module)
        return module
    else:
        import imp
        return imp.load_source(module_name, file_path)


def GetResolve():
    """
    Get the DaVinci Resolve application instance.
    
    This function imports the DaVinciResolveScript module and returns
    the Resolve application object using scriptapp("Resolve").
    
    Returns:
        The DaVinci Resolve application instance, or None if connection fails.
    """
    try:
        # The PYTHONPATH needs to be set correctly for this import statement to work.
        # An alternative is to import the DaVinciResolveScript by specifying absolute path (see ExceptionHandler logic)
        import DaVinciResolveScript as bmd
    except ImportError:
        # Determine platform-specific default path
        expectedPath = None
        
        if sys.platform.startswith("darwin"):
            expectedPath = "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules/"
        elif sys.platform.startswith("win") or sys.platform.startswith("cygwin"):
            programdata = os.getenv('PROGRAMDATA')
            if programdata:
                expectedPath = os.path.join(programdata, "Blackmagic Design", "DaVinci Resolve", "Support", "Developer", "Scripting", "Modules")
            else:
                print("[WARNING] PROGRAMDATA environment variable not found on Windows")
                expectedPath = r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules"
        elif sys.platform.startswith("linux"):
            expectedPath = "/opt/resolve/Developer/Scripting/Modules/"
        
        if not expectedPath or not os.path.exists(expectedPath):
            print(f"[WARNING] Default Resolve scripting module path does not exist: {expectedPath}")
            return None

        # Check if the default path has the module
        print(f"[INFO] Unable to find DaVinciResolveScript from $PYTHONPATH - trying default location: {expectedPath}")
        try:
            script_path = os.path.join(expectedPath, "DaVinciResolveScript.py")
            if not os.path.exists(script_path):
                print(f"[ERROR] DaVinciResolveScript.py not found at: {script_path}")
                return None
            
            load_source('DaVinciResolveScript', script_path)
            import DaVinciResolveScript as bmd
        except Exception as ex:
            print("[ERROR] Unable to load DaVinciResolveScript module")
            print(f"Expected location: {expectedPath}")
            print(f"Exception: {ex}")
            return None

    return bmd.scriptapp("Resolve")


def connect_to_resolve():
    """
    Connect to DaVinci Resolve and return the Resolve application instance.
    
    This is a compatibility wrapper for MagicMask-Lite.
    
    Returns:
        The DaVinci Resolve application instance, or None if connection fails.
    """
    return GetResolve()


def get_resolve_instance():
    """
    Get the DaVinci Resolve application instance.
    
    This is a compatibility wrapper for MagicMask-Lite.
    
    Returns:
        The DaVinci Resolve application instance, or None if connection fails.
    """
    return GetResolve()
