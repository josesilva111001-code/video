from pathlib import Path
from src.audio.timeline import SceneCue


def _format_timestamp(seconds: float) -> str:
    total_ms = max(0, round(seconds * 1000))
    hours, rem = divmod(total_ms, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1_000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def write_srt(cues: list[SceneCue], destination: Path) -> Path:
    blocks = [
        f"{cue.index}\n"
        f"{_format_timestamp(cue.start)} --> {_format_timestamp(cue.end)}\n"
        f"{cue.text}\n"
        for cue in cues
    ]
    destination.write_text("\n".join(blocks), encoding="utf-8")
    return destination
