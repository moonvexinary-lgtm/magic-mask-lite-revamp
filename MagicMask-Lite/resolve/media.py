"""
Media Handling Module for MagicMask-Lite.

This module provides functions for media handling operations
including retrieving clips, timeline media, and media information
from DaVinci Resolve.
"""


def get_current_clip(resolve):
    """
    Get the currently selected clip in the timeline or media pool.
    
    Args:
        resolve: The DaVinci Resolve instance.
    
    Returns:
        The current clip object or None if no clip is selected.
    
    Note:
        Uses a two-step approach for maximum compatibility:
        1. First tries timeline.GetSelectedClips() - prioritizes timeline selections
        2. Falls back to MediaPool.GetCurrentItem() - works for Media Pool selections
        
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
        
        # Method 1: Try timeline selected clips FIRST (higher priority)
        current_timeline = current_project.GetCurrentTimeline()
        if current_timeline:
            try:
                selected_clips = current_timeline.GetSelectedClips()
                if selected_clips and len(selected_clips) > 0:
                    return selected_clips[0]
            except AttributeError:
                # GetSelectedClips() not available in this Resolve version
                pass
        
        # Method 2: Fallback to Media Pool current item
        media_pool = current_project.GetMediaPool()
        if media_pool:
            selected_item = media_pool.GetCurrentItem()
            if selected_item:
                return selected_item
        
        return None
    except Exception as e:
        print(f"[WARNING] Could not get current clip: {e}")
        return None


def get_timeline_media(resolve, timeline) -> list:
    """
    Get all media items from a timeline.
    
    Args:
        resolve: The DaVinci Resolve instance.
        timeline: The timeline object.
    
    Returns:
        list: List of media items in the timeline.
    """
    try:
        if not timeline:
            return []
        
        media_items = []
        
        # Get video track items
        video_track_count = timeline.GetTrackCount("video")
        for track_index in range(1, int(video_track_count) + 1):
            clips = timeline.GetItemListInTrack("video", track_index)
            if clips:
                media_items.extend(clips)
        
        # Get audio track items
        audio_track_count = timeline.GetTrackCount("audio")
        for track_index in range(1, int(audio_track_count) + 1):
            clips = timeline.GetItemListInTrack("audio", track_index)
            if clips:
                media_items.extend(clips)
        
        return media_items
    except Exception as e:
        print(f"[WARNING] Could not get timeline media: {e}")
        return []


def get_media_path(media_item) -> str:
    """
    Get the file path of a media item.
    
    Args:
        media_item: The media item object (clip or media pool item).
    
    Returns:
        str: File path of the media item, or None if unavailable.
    """
    try:
        if not media_item:
            return None
        
        # Try to get the file path from clip properties
        file_path = media_item.GetClipProperty("File Path")
        if file_path:
            return file_path
        
        # Alternative: try "File Name" property
        file_name = media_item.GetClipProperty("File Name")
        if file_name:
            return file_name
        
        return None
    except Exception as e:
        print(f"[WARNING] Could not get media path: {e}")
        return None


def validate_media(media_item) -> bool:
    """
    Validate that a media item is accessible and not offline.
    
    Args:
        media_item: The media item object.
    
    Returns:
        bool: True if media is valid, False otherwise.
    """
    try:
        if not media_item:
            return False
        
        # Check if the clip has a valid name
        clip_name = media_item.GetName()
        if not clip_name:
            return False
        
        # Check if the clip has a valid file path
        file_path = get_media_path(media_item)
        if not file_path:
            return False
        
        return True
    except Exception as e:
        print(f"[WARNING] Media validation failed: {e}")
        return False


def get_media_info(media_item) -> dict:
    """
    Get detailed information about a media item.
    
    Args:
        media_item: The media item object.
    
    Returns:
        dict: Dictionary containing media information (duration, resolution, etc.)
              Returns empty dict if info cannot be retrieved.
    """
    try:
        if not media_item:
            return {}
        
        info = {}
        
        # Get basic properties
        info["name"] = media_item.GetName()
        info["file_path"] = get_media_path(media_item)
        
        # Get duration (in frames)
        duration = media_item.GetClipProperty("Duration")
        if duration:
            info["duration"] = duration
        
        # Get resolution
        width = media_item.GetClipProperty("Width")
        height = media_item.GetClipProperty("Height")
        if width and height:
            info["resolution"] = f"{width}x{height}"
            info["width"] = int(width)
            info["height"] = int(height)
        
        # Get frame rate
        frame_rate = media_item.GetClipProperty("Frame Rate")
        if frame_rate:
            info["frame_rate"] = frame_rate
        
        return info
    except Exception as e:
        print(f"[WARNING] Could not get media info: {e}")
        return {}
