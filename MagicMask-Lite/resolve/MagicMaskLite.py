"""
MagicMask-Lite - DaVinci Resolve Utility Script

This is the MAIN script that runs when launched from the launcher.
It connects to the DaVinci Resolve API and verifies the connection,
detecting the current project and timeline.

DO NOT place this file directly in the Utility folder.
Instead, use MagicMaskLite_Launcher.py as the entry point.
"""

import sys
import os


def log_info(message):
    """Print an info message with prefix."""
    print(f"[INFO] {message}")


def log_success(message):
    """Print a success message with prefix."""
    print(f"[SUCCESS] {message}")


def log_error(message):
    """Print an error message with prefix."""
    print(f"[ERROR] {message}")


def log_warning(message):
    """Print a warning message with prefix."""
    print(f"[WARNING] {message}")


def get_resolve_version(resolve):
    """
    Get the DaVinci Resolve version.
    
    Args:
        resolve: The DaVinci Resolve application instance.
    
    Returns:
        str: Version string (e.g., "18.6.0") or "Unknown" if unavailable.
    """
    try:
        version_dict = resolve.GetVersion()
        if version_dict:
            # Version dict typically has keys: major, minor, patch
            major = version_dict.get('major', 'Unknown')
            minor = version_dict.get('minor', 'x')
            patch = version_dict.get('patch', 'x')
            return f"{major}.{minor}.{patch}"
    except Exception:
        pass
    return "Unknown"


def get_project_info(resolve):
    """
    Get information about the current project.
    
    Args:
        resolve: The DaVinci Resolve application instance.
    
    Returns:
        dict: Project information or None if unavailable.
    """
    try:
        project_manager = resolve.GetProjectManager()
        if not project_manager:
            return None
        
        current_project = project_manager.GetCurrentProject()
        if not current_project:
            return None
        
        project_info = {
            "name": current_project.GetName(),
            "framerate": current_project.GetSetting("timelineFrameRate"),
            "resolution_width": current_project.GetSetting("timelineResolutionWidth"),
            "resolution_height": current_project.GetSetting("timelineResolutionHeight"),
        }
        
        return project_info
    except Exception as e:
        log_warning(f"Could not retrieve project information: {e}")
        return None


def get_timeline_info(resolve):
    """
    Get information about the current timeline.
    
    Args:
        resolve: The DaVinci Resolve application instance.
    
    Returns:
        dict: Timeline information or None if unavailable.
    """
    try:
        project_manager = resolve.GetProjectManager()
        if not project_manager:
            return None
        
        current_project = project_manager.GetCurrentProject()
        if not current_project:
            return None
        
        current_timeline = current_project.GetCurrentTimeline()
        if not current_timeline:
            return None
        
        timeline_info = {
            "name": current_timeline.GetName(),
        }
        
        # Get track counts
        video_tracks = current_timeline.GetTrackCount("video")
        audio_tracks = current_timeline.GetTrackCount("audio")
        subtitle_tracks = current_timeline.GetTrackCount("subtitle")
        
        timeline_info["video_tracks"] = int(video_tracks)
        timeline_info["audio_tracks"] = int(audio_tracks)
        timeline_info["subtitle_tracks"] = int(subtitle_tracks)
        
        return timeline_info
    except Exception as e:
        log_warning(f"Could not retrieve timeline information: {e}")
        return None


def main():
    """Main entry point for the MagicMask-Lite utility script."""
    print("=" * 60)
    print("MagicMask-Lite - DaVinci Resolve Connection Test")
    print("=" * 60)
    
    # Import resolve_api module
    try:
        from resolve import resolve_api
        log_info("Successfully imported resolve.resolve_api module")
    except ImportError as e:
        log_error(f"Cannot import resolve.resolve_api: {e}")
        return False
    
    # Connect to DaVinci Resolve using the official API
    # connect_to_resolve() returns the Resolve application object directly
    resolve = resolve_api.connect_to_resolve()
    
    if resolve is None:
        log_error("Unable to connect to DaVinci Resolve")
        print("\nPossible causes:")
        print("  - DaVinci Resolve is not running")
        print("  - Scripting is disabled")
        print("  - DaVinciResolveScript.py cannot be found")
        return False
    
    log_success("Connected to DaVinci Resolve")
    log_success("Resolve instance created")
    
    # Get and display Resolve version
    resolve_version = get_resolve_version(resolve)
    log_info(f"Resolve Version: {resolve_version}")
    
    # Get the current project
    project_info = get_project_info(resolve)
    
    if project_info:
        log_info(f"Current Project: {project_info['name']}")
        log_info(f"Project Framerate: {project_info['framerate']}")
        log_info(f"Project Resolution: {project_info['resolution_width']}x{project_info['resolution_height']}")
    else:
        log_warning("No project is currently open.")
    
    # Get the current timeline
    timeline_info = get_timeline_info(resolve)
    
    if timeline_info:
        log_info(f"Current Timeline: {timeline_info['name']}")
        log_info(f"Video Tracks: {timeline_info['video_tracks']}")
        log_info(f"Audio Tracks: {timeline_info['audio_tracks']}")
        log_info(f"Subtitle Tracks: {timeline_info['subtitle_tracks']}")
    else:
        log_warning("No timeline is currently open.")
    
    # Test selected clip detection
    selected_clip_info = get_selected_clip_info(resolve)
    
    if selected_clip_info:
        log_info(f"Selected Clip: {selected_clip_info}")
    else:
        log_warning("No clip is currently selected.")
    
    print("\n" + "=" * 60)
    log_info("Connection test complete.")
    log_info("MagicMask-Lite foundation is ready.")
    print("=" * 60)
    
    return True


def get_selected_clip_info(resolve) -> str:
    """
    Get information about the currently selected clip in the timeline.
    
    Args:
        resolve: The DaVinci Resolve application instance.
    
    Returns:
        str: The name of the selected clip, or None if no clip is selected.
    
    Note:
        Uses a two-step approach for maximum compatibility:
        1. First tries timeline.GetSelectedClips() - works when clips are selected on timeline
        2. Falls back to media_pool.GetCurrentItem() - works for Media Pool selections
        
        This order prioritizes timeline selections as they are more relevant
        for rotoscoping workflows.
    """
    try:
        project_manager = resolve.GetProjectManager()
        if not project_manager:
            return None
        
        current_project = project_manager.GetCurrentProject()
        if not current_project:
            return None
        
        # Method 1: Try timeline selected clips FIRST (higher priority for timeline work)
        # GetSelectedClips() exists in newer DaVinci Resolve versions (17+)
        current_timeline = current_project.GetCurrentTimeline()
        if current_timeline:
            try:
                selected_clips = current_timeline.GetSelectedClips()
                if selected_clips and len(selected_clips) > 0:
                    clip = selected_clips[0]
                    clip_name = clip.GetName()
                    if clip_name:
                        return clip_name
            except AttributeError:
                # GetSelectedClips() not available in this Resolve version
                pass
        
        # Method 2: Fallback to Media Pool current item
        # This is the official API pattern for getting selected items
        media_pool = current_project.GetMediaPool()
        if media_pool:
            selected_item = media_pool.GetCurrentItem()
            if selected_item:
                clip_name = selected_item.GetName()
                if clip_name:
                    return clip_name
        
        return None
    except Exception as e:
        log_warning(f"Could not get selected clip info: {e}")
        return None


if __name__ == "__main__":
    main()
