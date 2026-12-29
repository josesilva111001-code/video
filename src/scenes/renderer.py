import shutil
import subprocess
from pathlib import Path
from src.audio.timeline import SceneCue

RESOLUTIONS = {
    "short": (1080, 1920),
    "long": (1920, 1080),
}


def _escape_drawtext(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace("'", "\\'")
        .replace("%", "\\%")
    )


def render_video(
    cues: list[SceneCue],
    output_mp4: Path,
    video_format: str = "short",
    fps: int = 30,
) -> Path:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg não encontrado no PATH. Instala o FFmpeg primeiro.")
    if not cues:
        raise ValueError("O guião não tem cenas para renderizar.")

    width, height = RESOLUTIONS[video_format]
    total_duration = cues[-1].end
    font_size = 54 if video_format == "short" else 48

    inputs: list[str] = []
    filters: list[str] = []
    concat_refs: list[str] = []

    for i, cue in enumerate(cues):
        color = cue.bg_color.lstrip("#")
        inputs.extend([
            "-f",
            "lavfi",
            "-i",
            f"color=c=0x{color}:s={width}x{height}:d={cue.duration}:r={fps}",
        ])
        escaped = _escape_drawtext(cue.text)
        filters.append(
            f"[{i}:v]"
            f"fade=t=in:st=0:d=0.25,"
            f"fade=t=out:st={max(0.0, cue.duration - 0.25):.2f}:d=0.25,"
            f"drawtext=text='{escaped}':fontcolor=white:fontsize={font_size}:"
            f"x=(w-text_w)/2:y=(h-text_h)/2"
            f"[v{i}]"
        )
        concat_refs.append(f"[v{i}]")

    filters.append(f"{''.join(concat_refs)}concat=n={len(cues)}:v=1:a=0[outv]")

    cmd = [
        "ffmpeg",
        "-y",
        *inputs,
        "-filter_complex",
        ";".join(filters),
        "-map",
        "[outv]",
        "-t",
        f"{total_duration:.2f}",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        str(output_mp4),
    ]
    subprocess.run(cmd, check=True)
    return output_mp4
