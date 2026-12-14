#!/usr/bin/env python3
"""
DaVinci Resolve CLI & Resolver Automation Tool
Implements:
1. Resolver project structure scaffolding, render export, and zip archiving
2. DaVinci Resolve Studio Python Scripting API (DaVinciResolveScript) automation
3. Universal EDL timeline generation
"""

import os
import sys
import json
import shutil
import zipfile
import argparse
from pathlib import Path
from typing import Dict, Any, List, Optional

# Default directories (can be overridden via config)
DEFAULT_CONFIG_PATH = Path.home() / ".resolver.config.json"

DEFAULT_SUBFOLDERS = [
    "Footage",
    "Audio",
    "Exports",
    "Cache",
    "Proxies",
    "Gallery",
    "ResolveProjectFiles"
]

class DaVinciResolverCLI:
    def __init__(self, config_path: Optional[Path] = None):
        self.config_path = config_path or DEFAULT_CONFIG_PATH
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        base_dir = Path(os.environ.get("RESOLVER_PROJECTS_DIR", str(Path.home() / "Documents" / "DaVinciProjects")))
        default_cfg = {
            "projectRootDirectory": str(base_dir / "Projects"),
            "projectExportRootDirectory": str(base_dir / "Exports"),
            "projectArchiveRootDirectory": str(base_dir / "Archive")
        }
        if self.config_path.exists():
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    user_cfg = json.load(f)
                    default_cfg.update(user_cfg)
            except Exception:
                pass
        return default_cfg

    def save_config(self):
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2)

    def scaffold_project(self, project_name: str) -> Dict[str, Any]:
        """Creates a self-contained DaVinci Resolve project structure."""
        root = Path(self.config["projectRootDirectory"])
        proj_dir = root / project_name
        
        if proj_dir.exists():
            return {
                "status": "error",
                "message": f"Project directory '{proj_dir}' already exists."
            }

        proj_dir.mkdir(parents=True, exist_ok=True)
        created_subfolders = []
        for sub in DEFAULT_SUBFOLDERS:
            sub_path = proj_dir / sub
            sub_path.mkdir(exist_ok=True)
            created_subfolders.append(sub)

        # Write manifest metadata
        manifest = {
            "project_name": project_name,
            "created_at": str(Path(__file__).stat().st_mtime),
            "subfolders": created_subfolders
        }
        with open(proj_dir / "resolver.project.json", "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)

        return {
            "status": "success",
            "project_name": project_name,
            "project_directory": str(proj_dir),
            "subfolders": created_subfolders
        }

    def export_project(self, project_name: str) -> Dict[str, Any]:
        """Copies render artifacts from project Exports folder to central export repo."""
        root = Path(self.config["projectRootDirectory"])
        proj_dir = root / project_name
        exports_src = proj_dir / "Exports"
        central_export = Path(self.config["projectExportRootDirectory"])

        if not exports_src.exists():
            return {"status": "error", "message": f"Project exports directory '{exports_src}' not found."}

        central_export.mkdir(parents=True, exist_ok=True)
        files = list(exports_src.glob("*"))
        if not files:
            return {"status": "warning", "message": "No exported files found in project Exports directory."}

        copied = []
        for file in files:
            if file.is_file():
                dest = central_export / file.name
                shutil.copy2(str(file), str(dest))
                copied.append(file.name)

        return {
            "status": "success",
            "project_name": project_name,
            "copied_files": copied,
            "destination": str(central_export)
        }

    def archive_project(self, project_name: str) -> Dict[str, Any]:
        """Zips project into central archive directory."""
        root = Path(self.config["projectRootDirectory"])
        proj_dir = root / project_name
        archive_dir = Path(self.config["projectArchiveRootDirectory"])

        if not proj_dir.exists():
            return {"status": "error", "message": f"Project directory '{proj_dir}' not found."}

        archive_dir.mkdir(parents=True, exist_ok=True)
        zip_path = archive_dir / f"{project_name}.zip"

        if zip_path.exists():
            zip_path.unlink()

        with zipfile.ZipFile(str(zip_path), "w", zipfile.ZIP_DEFLATED) as zipf:
            for root_dir, _, files in os.walk(str(proj_dir)):
                for file in files:
                    full_path = Path(root_dir) / file
                    rel_path = full_path.relative_to(proj_dir.parent)
                    zipf.write(str(full_path), str(rel_path))

        return {
            "status": "success",
            "project_name": project_name,
            "archive_path": str(zip_path),
            "size_bytes": zip_path.stat().st_size
        }

    def connect_resolve(self) -> Any:
        """Attempts to connect to live DaVinci Resolve instance."""
        # Check standard Windows / Mac / Linux Scripting paths
        possible_paths = [
            r"C:\Program Files\Blackmagic Design\DaVinci Resolve\Developer\Scripting\Modules",
            r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules",
            "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules",
            "/opt/resolve/Developer/Scripting/Modules"
        ]
        for p in possible_paths:
            if os.path.exists(p) and p not in sys.path:
                sys.path.append(p)

        try:
            import DaVinciResolveScript as dvr
            return dvr.scriptapp("Resolve")
        except Exception:
            return None

    def build_resolve_timeline(
        self,
        project_name: str,
        timeline_name: str,
        media_files: List[str],
        fps: float = 24.0
    ) -> Dict[str, Any]:
        """Creates a timeline in DaVinci Resolve via live scripting API."""
        resolve = self.connect_resolve()
        if not resolve:
            return {
                "status": "offline",
                "message": "Could not connect to DaVinci Resolve. Ensure Resolve Studio is running with External Scripting enabled."
            }

        project_manager = resolve.GetProjectManager()
        project = project_manager.GetCurrentProject()
        if not project or project.GetName() != project_name:
            project = project_manager.CreateProject(project_name) or project_manager.GetCurrentProject()

        media_pool = project.GetMediaPool()
        root_folder = media_pool.GetRootFolder()

        # Import media items if provided
        imported_clips = []
        if media_files:
            valid_files = [f for f in media_files if os.path.exists(f)]
            if valid_files:
                imported_clips = media_pool.ImportMedia(valid_files)

        # Create Timeline
        timeline = media_pool.CreateEmptyTimeline(timeline_name)
        if not timeline:
            timeline = project.GetCurrentTimeline()

        return {
            "status": "success",
            "project": project.GetName(),
            "timeline": timeline.GetName() if timeline else timeline_name,
            "imported_clips_count": len(imported_clips) if imported_clips else 0
        }

    def generate_edl(self, project_name: str, clips: List[Dict[str, Any]], fps: float = 24.0) -> str:
        """Generates standard universal EDL text."""
        edl_lines = [
            f"TITLE: {project_name}",
            "FCM: NON-DROP FRAME",
            ""
        ]
        current_frame = 0
        fps_int = int(fps)

        def tc(f: int) -> str:
            ff = f % fps_int
            tot_s = f // fps_int
            ss = tot_s % 60
            mm = (tot_s // 60) % 60
            hh = tot_s // 3600
            return f"{hh:02d}:{mm:02d}:{ss:02d}:{ff:02d}"

        for i, clip in enumerate(clips, start=1):
            dur_frames = int(clip.get("duration", 4.0) * fps)
            start_tc = tc(current_frame)
            end_tc = tc(current_frame + dur_frames)
            clip_name = clip.get("name", f"Clip_{i:02d}")
            edl_lines.append(f"{i:03d}  AX       V     C        00:00:00:00 {tc(dur_frames)} {start_tc} {end_tc}")
            edl_lines.append(f"* FROM CLIP NAME: {clip_name}")
            edl_lines.append("")
            current_frame += dur_frames

        return "\n".join(edl_lines)

def main():
    parser = argparse.ArgumentParser(description="DaVinci Resolve CLI & Resolver Automation")
    subparsers = parser.add_subparsers(dest="command", help="Subcommand to run")

    # scaffold
    scaffold_p = subparsers.add_parser("scaffold", help="Scaffold a new self-contained DaVinci project folder")
    scaffold_p.add_argument("name", help="Name of the project")

    # export
    export_p = subparsers.add_parser("export", help="Export render artifacts to central publish directory")
    export_p.add_argument("name", help="Name of the project")

    # archive
    archive_p = subparsers.add_parser("archive", help="Archive project folder into a zip file")
    archive_p.add_argument("name", help="Name of the project")

    # timeline
    tl_p = subparsers.add_parser("timeline", help="Create timeline or export EDL")
    tl_p.add_argument("name", help="Project name")
    tl_p.add_argument("--timeline-name", default="Main_Timeline", help="Timeline name")
    tl_p.add_argument("--fps", type=float, default=24.0, help="Frame rate")
    tl_p.add_argument("--edl-only", action="store_true", help="Generate EDL output only")

    # status
    subparsers.add_parser("status", help="Show DaVinci Resolve connection status and configuration")

    args = parser.parse_args()
    cli = DaVinciResolverCLI()

    if args.command == "scaffold":
        res = cli.scaffold_project(args.name)
        print(json.dumps(res, indent=2))
    elif args.command == "export":
        res = cli.export_project(args.name)
        print(json.dumps(res, indent=2))
    elif args.command == "archive":
        res = cli.archive_project(args.name)
        print(json.dumps(res, indent=2))
    elif args.command == "timeline":
        if args.edl_only:
            edl = cli.generate_edl(args.name, [{"name": "Shot_01", "duration": 5.0}], fps=args.fps)
            print(edl)
        else:
            res = cli.build_resolve_timeline(args.name, args.timeline_name, [], fps=args.fps)
            print(json.dumps(res, indent=2))
    elif args.command == "status":
        resolve = cli.connect_resolve()
        status = {
            "davinci_resolve_connected": bool(resolve),
            "config": cli.config
        }
        print(json.dumps(status, indent=2))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
