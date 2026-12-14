---
name: davinci-resolve-cli
description: |
  Comprehensive CLI and Python automation interface for DaVinci Resolve Studio and Resolver project lifecycle management.
  Use when the user asks to:
  - Scaffold self-contained DaVinci Resolve project folder structures (Footage, Audio, Exports, Cache, Proxies, Gallery).
  - Analyze video keyframes / scene cuts and automatically generate DaVinci Resolve timeline markers.
  - Export render artifacts or publish outputs to central distribution directories.
  - Compress and archive finished DaVinci Resolve projects into zip repositories.
  - Automate DaVinci Resolve Studio timelines via Python scripting (`DaVinciResolveScript`).
  - Import video clips (e.g. from MiniMax-H3) and sync voiceover audio stems on the timeline.
  - Generate universal Edit Decision Lists (.edl) or DaVinci Marker CSV interchange files.
---

# DaVinci Resolve CLI & Resolver Automation

A complete, stateful command-line interface and scripting harness for managing DaVinci Resolve projects, timeline editing, keyframe marker detection, and render delivery. Incorporates the **Resolver** self-contained project pattern.

---

## 1. Installation & Environment Setup

### Scripting Prerequisites (DaVinci Resolve Studio)
1. In DaVinci Resolve, open **Preferences > System > General > External scripting using:** and select **Local** or **Network**.
2. Set environment paths if necessary:
   - **Windows:** `C:\Program Files\Blackmagic Design\DaVinci Resolve\Developer\Scripting\Modules`
   - **macOS:** `/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules`
   - **Linux:** `/opt/resolve/Developer/Scripting/Modules`

---

## 2. CLI Command Reference

Execute commands using Python:

```bash
# Scaffold a new self-contained project folder hierarchy
python backend/app/services/davinci_cli.py scaffold "Project_Name"

# Export render artifacts from project Exports/ to central publish directory
python backend/app/services/davinci_cli.py export "Project_Name"

# Compress and archive finished project to zip archive folder
python backend/app/services/davinci_cli.py archive "Project_Name"

# Create a timeline in active DaVinci Resolve project
python backend/app/services/davinci_cli.py timeline "Project_Name" --timeline-name "Main_Cut" --fps 24.0

# Generate standard EDL text for timeline import
python backend/app/services/davinci_cli.py timeline "Project_Name" --edl-only --fps 24.0

# Generate DaVinci Resolve Marker CSV from keyframes JSON
python backend/app/services/davinci_cli.py markers --json keyframes.json --format csv --fps 24.0

# Generate EDL Marker Locators from keyframes JSON
python backend/app/services/davinci_cli.py markers --json keyframes.json --format edl --fps 24.0

# Push markers directly into active DaVinci Resolve Studio timeline
python backend/app/services/davinci_cli.py markers --json keyframes.json --format apply

# Check connection status to live DaVinci Resolve instance
python backend/app/services/davinci_cli.py status
```

---

## 3. Project Folder Architecture (Resolver Pattern)

When `scaffold` is executed, the following structure is created:

```text
Project_Name/
├── Footage/               # Raw video clips & MiniMax-H3 renders
├── Audio/                 # Dialogue, voice clones & sound effects
├── Exports/               # Final rendered videos & timeline exports
├── Cache/                 # Fusion cache & render cache
├── Proxies/               # Optimized media proxies
├── Gallery/               # Stills & color grading powergrades
├── ResolveProjectFiles/   # .drp project backup archives
└── resolver.project.json  # Metadata manifest
```

---

## 4. Video Keyframe & Scene Detection Workflow

Video scene cuts and motion transitions are detected using the `VideoKeyframeService` (`PyAV` + `NumPy`):

```python
from app.services.video_keyframe_service import video_keyframe_service
from app.services.davinci_cli import davinci_cli

# 1. Analyze video and extract keyframes
analysis = video_keyframe_service.analyze_video(
    video_path="/path/to/rendered_video.mp4",
    threshold=0.35,
    min_scene_len_frames=12
)

# 2. Push markers directly into active DaVinci Resolve timeline:
davinci_cli.apply_timeline_markers(
    project_name="My_Project",
    timeline_name="Main_Timeline",
    markers=analysis["keyframes"],
    default_color="Cyan"
)

# 3. Or export standard CSV for manual import:
csv_content = davinci_cli.generate_marker_csv(analysis["keyframes"], fps=analysis["fps"])
```

---

## 5. Python Scripting Integration (`DaVinciResolveScript`)

To execute advanced timeline operations inside DaVinci Resolve Studio:

```python
import sys
import DaVinciResolveScript as dvr_script

# Connect to Resolve
resolve = dvr_script.scriptapp("Resolve")
pm = resolve.GetProjectManager()
project = pm.GetCurrentProject() or pm.CreateProject("My_Project")
media_pool = project.GetMediaPool()

# Import video footage & voiceover audio
footage_clips = media_pool.ImportMedia(["/path/to/footage/shot_01.mp4"])
audio_clips = media_pool.ImportMedia(["/path/to/audio/voiceover.wav"])

# Create timeline & append
timeline = media_pool.CreateEmptyTimeline("Master_Timeline")
media_pool.AppendToTimeline(footage_clips)
media_pool.AppendToTimeline(audio_clips)

# Add markers at specific frame timestamps
timeline.AddMarker(0, "Cyan", "Shot 01", "Opening Scene", 1, "")
timeline.AddMarker(144, "Blue", "Shot 02", "Action Cut", 1, "")

print("Timeline and markers assembled successfully!")
```

---

## 6. Universal EDL & CSV Marker Import

For software compatibility without live API connection:
1. **Importing Markers via CSV**: In DaVinci Resolve, right-click the timeline in the media pool or edit page $\to$ **Timelines > Import > Timeline Markers from EDL or CSV...**
2. **Importing Timeline via EDL**: In DaVinci Resolve $\to$ **File > Import Timeline > Import AAF, EDL, XML...** and select the `.edl` file.
