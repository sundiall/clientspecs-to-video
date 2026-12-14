"""
Episode Automation & DaVinci Resolve Pipeline Harness
clientspecs-to-video Series Pipeline

Automates the generation, compositing, and rendering of 5-second Intro and Outro
sequences for multi-episode series in 9:16 Vertical 4K (2160x3840) @ 30 FPS.
"""

import os
import sys
import json
import argparse
from pathlib import Path

DEFAULT_EPISODES = [
    {
        "episode": 1,
        "title": "The Departure",
        "chapter_label": "Chapter 1: The Departure",
        "intro_freeze_frame": "Footage/Episodes/ep1_freeze_frame.png",
        "outro_final_line": "And the journey began.",
    },
]


def load_series_manifest(root_dir: Path):
    """Load episode definitions from series_manifest.json or series_manifest.example.json."""
    for name in ("series_manifest.json", "series_manifest.example.json"):
        manifest_path = root_dir / name
        if manifest_path.is_file():
            with open(manifest_path, "r", encoding="utf-8") as f:
                return json.load(f)
    return DEFAULT_EPISODES


def check_davinci_connection():
    """Check if DaVinci Resolve Studio scripting API is reachable."""
    try:
        import DaVinciResolveScript as dvr_script
        resolve = dvr_script.scriptapp("Resolve")
        if resolve:
            project_manager = resolve.GetProjectManager()
            current_project = project_manager.GetCurrentProject()
            project_name = current_project.GetName() if current_project else "No active project"
            return True, f"Connected to DaVinci Resolve (Active Project: {project_name})"
    except ImportError:
        pass
    except Exception as e:
        return False, f"Connection error: {e}"
    return False, "DaVinci Resolve Studio scripting API not detected or Resolve is not running."


def scaffold_episode_slots(root_dir: Path):
    """Ensure all episode placeholder folders, logs, and mock inputs exist."""
    episodes = load_series_manifest(root_dir)
    episodes_dir = root_dir / "Footage" / "Episodes"
    exports_dir = root_dir / "Exports"
    episodes_dir.mkdir(parents=True, exist_ok=True)
    exports_dir.mkdir(parents=True, exist_ok=True)

    manifest_path = root_dir / "series_manifest.json"
    if not manifest_path.is_file():
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(episodes, f, indent=2, ensure_ascii=False)
        print(f"[OK] Series manifest written to: {manifest_path}")
    else:
        print(f"[OK] Using existing series manifest: {manifest_path}")

    for ep in episodes:
        ep_export_dir = exports_dir / f"Ep{ep['episode']}_{ep['title'].replace(' ', '_')}"
        ep_export_dir.mkdir(parents=True, exist_ok=True)
        print(f"  - Slot ready: Episode {ep['episode']} ({ep['title']}) -> {ep_export_dir}")


def generate_episode_spec(episode_num: int, root_dir: Path):
    """Generate the exact compositing metadata and Fusion parameter injection for a single episode."""
    episodes = load_series_manifest(root_dir)
    ep = next((e for e in episodes if e["episode"] == episode_num), None)
    if not ep:
        print(f"[ERROR] Episode {episode_num} not found in series manifest.")
        return False

    spec = {
        "series": "clientspecs-to-video",
        "episode": ep["episode"],
        "title": ep["title"],
        "chapter_text": ep["chapter_label"],
        "target_resolution": "2160x3840 (Vertical 4K 9:16)",
        "target_fps": 30.0,
        "duration_frames": 150,  # 5.0s @ 30fps
        "intro_base_plate": str(root_dir / "Footage" / "BasePlates" / "intro_base_plate_5s.mp4"),
        "outro_base_plate": str(root_dir / "Footage" / "BasePlates" / "outro_base_plate_5s.mp4"),
        "freeze_frame_path": str(root_dir / ep["intro_freeze_frame"]),
        "export_intro_master": str(root_dir / "Exports" / f"Ep{ep['episode']}_{ep['title'].replace(' ', '_')}" / "intro_master_4k30.mov"),
        "export_outro_master": str(root_dir / "Exports" / f"Ep{ep['episode']}_{ep['title'].replace(' ', '_')}" / "outro_master_4k30.mov"),
        "davinci_settings": {
            "super_scale": "Super Scale 2x Enhanced / 4x",
            "sharpness": 0.5,
            "noise_reduction": 0.1,
            "color_science": "DaVinci YRGB Color Managed",
        },
    }

    out_file = root_dir / "Exports" / f"Ep{ep['episode']}_{ep['title'].replace(' ', '_')}" / "pipeline_spec.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(spec, f, indent=2, ensure_ascii=False)

    print(f"\n=======================================================")
    print(f" PIPELINE SPECIFICATION: EPISODE {ep['episode']} - {ep['title']}")
    print(f"=======================================================")
    print(f" Chapter Label : {spec['chapter_text']}")
    print(f" Freeze Frame  : {spec['freeze_frame_path']}")
    print(f" Resolution    : {spec['target_resolution']} @ {spec['target_fps']} fps")
    print(f" Intro Output  : {spec['export_intro_master']}")
    print(f" Outro Output  : {spec['export_outro_master']}")
    print(f" Spec saved to : {out_file}\n")
    return True


def main():
    parser = argparse.ArgumentParser(description="Series Intro/Outro DaVinci Resolve Automation")
    parser.add_argument("--scaffold", action="store_true", help="Scaffold all episode directories and manifest")
    parser.add_argument("--status", action="store_true", help="Check DaVinci Resolve connection status")
    parser.add_argument("--episode", type=int, help="Process a single episode by number")
    parser.add_argument("--all", action="store_true", help="Process and prepare specs for all manifest episodes")

    args = parser.parse_args()
    root_dir = Path(__file__).resolve().parent.parent

    if args.status:
        connected, msg = check_davinci_connection()
        print(f"[STATUS] {msg}")
        return

    if args.scaffold:
        scaffold_episode_slots(root_dir)
        return

    if args.episode:
        generate_episode_spec(args.episode, root_dir)
        return

    if args.all:
        scaffold_episode_slots(root_dir)
        for ep in load_series_manifest(root_dir):
            generate_episode_spec(ep["episode"], root_dir)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
