import argparse
import json
from pathlib import Path
from src.audio.timeline import build_timeline
from src.captions.srt import write_srt
from src.scenes.renderer import RESOLUTIONS, render_video


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Gera vídeos curtos ou longos a partir de JSON.")
    parser.add_argument("script", type=Path, help="Caminho para o guião em JSON.")
    parser.add_argument(
        "--format",
        choices=tuple(RESOLUTIONS.keys()),
        default="short",
        help="Formato de saída: short (9:16) ou long (16:9).",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("output"),
        help="Pasta onde guardar o .mp4 e o .srt.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    script = json.loads(args.script.read_text(encoding="utf-8"))
    cues = build_timeline(script)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.script.stem
    srt_path = write_srt(cues, args.out_dir / f"{stem}.srt")
    mp4_path = render_video(cues, args.out_dir / f"{stem}.mp4", video_format=args.format)

    print(f"Vídeo criado: {mp4_path}")
    print(f"Legendas criadas: {srt_path}")


if __name__ == "__main__":
    main()
