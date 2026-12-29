# video

Pipeline simples em Python + FFmpeg para gerar vídeos animados curtos (`short`, 1080×1920) e longos (`long`, 1920×1080) a partir de um guião em JSON.

## Requisitos

- Python 3.10+
- FFmpeg instalado e disponível no `PATH` (`ffmpeg -version`)

## Como correr o exemplo

```bash
python -m src.main examples/demo.json --format short
python -m src.main examples/demo.json --format long
