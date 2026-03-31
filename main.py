"""
Illegal Parking Detector — Entry Point

Usage examples:
  # Step 1: Define no-parking zones
  python main.py zones --video data/road.mp4

  # Step 2: Run detection
  python main.py detect --video data/road.mp4

  # Step 3: Run detection on webcam, no preview window
  python main.py detect --video 0 --no-show
"""

import argparse
import os
import sys

DEFAULT_ZONE_FILE   = "zones/zones.npy"
DEFAULT_OUTPUT      = "output/output_annotated.mp4"
DEFAULT_LOG         = "output/violations.csv"
DEFAULT_MODEL       = "yolov8n.pt"
DEFAULT_CONF        = 0.4


def cmd_zones(args):
    from src.zone_editor import draw_zones
    os.makedirs(os.path.dirname(args.zones), exist_ok=True)
    draw_zones(args.video, args.zones)


def cmd_detect(args):
    from src.detector import run_detector
    os.makedirs("output", exist_ok=True)
    run_detector(
        source      = args.video,
        zone_file   = args.zones,
        output_path = args.output,
        log_path    = args.log,
        model_path  = args.model,
        conf        = args.conf,
        show        = not args.no_show,
    )


def main():
    parser = argparse.ArgumentParser(
        description="Illegal Parking Detector using YOLOv8",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command")

    # ── zones subcommand ──────────────────────────────────────────────────────
    p_zones = sub.add_parser("zones", help="Open the zone editor to draw no-parking zones")
    p_zones.add_argument("--video", required=True, help="Path to input video")
    p_zones.add_argument("--zones", default=DEFAULT_ZONE_FILE, help="Zone save path (.npy)")

    # ── detect subcommand ─────────────────────────────────────────────────────
    p_detect = sub.add_parser("detect", help="Run illegal parking detection on a video")
    p_detect.add_argument("--video",   required=True, help="Path to video (or '0' for webcam)")
    p_detect.add_argument("--zones",   default=DEFAULT_ZONE_FILE, help="Zone file path (.npy)")
    p_detect.add_argument("--output",  default=DEFAULT_OUTPUT,    help="Output video path")
    p_detect.add_argument("--log",     default=DEFAULT_LOG,       help="Violation CSV log path")
    p_detect.add_argument("--model",   default=DEFAULT_MODEL,     help="YOLOv8 model weights")
    p_detect.add_argument("--conf",    default=DEFAULT_CONF, type=float, help="Confidence threshold")
    p_detect.add_argument("--no-show", action="store_true", help="Disable live preview window")

    args = parser.parse_args()

    if args.command == "zones":
        cmd_zones(args)
    elif args.command == "detect":
        cmd_detect(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
