from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class SceneCue:
    index: int
    text: str
    start: float
    duration: float
    bg_color: str

    @property
    def end(self) -> float:
        return self.start + self.duration


def build_timeline(script: dict[str, Any]) -> list[SceneCue]:
    cues: list[SceneCue] = []
    cursor = 0.0

    for idx, raw in enumerate(script.get("scenes", []), start=1):
        duration = float(raw["duration"])
        cues.append(
            SceneCue(
                index=idx,
                text=str(raw["text"]).strip(),
                start=cursor,
                duration=duration,
                bg_color=str(raw.get("bg_color", "#1E293B")),
            )
        )
        cursor += duration

    return cues
