#!/usr/bin/env python3
"""
yt_transcript.py - Extrai transcrição e metadados de um vídeo do YouTube.

Uso:
    python scripts/yt_transcript.py <youtube_url>

Saída (JSON):
    {
        "title": "Título do vídeo",
        "channel": "Nome do canal",
        "url": "URL original",
        "video_id": "ID do vídeo",
        "transcript": "Texto completo da transcrição...",
        "language": "pt" | "en" | ...
    }

Dependências:
    pip install youtube-transcript-api yt-dlp
"""

import sys
import json
import re


def extract_video_id(url: str) -> str:
    patterns = [
        r"(?:v=|youtu\.be/|embed/|shorts/)([A-Za-z0-9_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise ValueError(f"Não foi possível extrair o ID do vídeo da URL: {url}")


def get_metadata(video_id: str) -> dict:
    """Tenta obter metadados via yt-dlp (título, canal)."""
    try:
        import yt_dlp
        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=False)
            return {
                "title": info.get("title", "Título desconhecido"),
                "channel": info.get("uploader", info.get("channel", "Canal desconhecido")),
                "duration_seconds": info.get("duration", 0),
            }
    except Exception:
        return {
            "title": "Título desconhecido",
            "channel": "Canal desconhecido",
            "duration_seconds": 0,
        }


def get_transcript(video_id: str) -> tuple[str, str]:
    """Retorna (texto_da_transcrição, idioma)."""
    from youtube_transcript_api import YouTubeTranscriptApi
    from youtube_transcript_api._errors import NoTranscriptFound, TranscriptsDisabled

    api = YouTubeTranscriptApi()

    try:
        transcript_list = api.list(video_id)

        # Prioridade: PT manual > EN manual > PT auto > EN auto > qualquer
        for lang in ["pt", "pt-BR"]:
            try:
                t = transcript_list.find_manually_created_transcript([lang])
                fetched = t.fetch()
                return " ".join(e.text for e in fetched), t.language_code
            except Exception:
                pass

        for lang in ["en", "en-US"]:
            try:
                t = transcript_list.find_manually_created_transcript([lang])
                fetched = t.fetch()
                return " ".join(e.text for e in fetched), t.language_code
            except Exception:
                pass

        # Geradas automaticamente
        for lang in ["pt", "pt-BR", "en", "en-US"]:
            try:
                t = transcript_list.find_generated_transcript([lang])
                fetched = t.fetch()
                return " ".join(e.text for e in fetched), t.language_code
            except Exception:
                pass

        # Qualquer disponível
        for t in transcript_list:
            fetched = t.fetch()
            return " ".join(e.text for e in fetched), t.language_code

    except (NoTranscriptFound, TranscriptsDisabled) as e:
        raise RuntimeError(f"Transcrição não disponível: {e}")

    raise RuntimeError("Nenhuma transcrição encontrada para este vídeo.")


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "URL não fornecida. Uso: python yt_transcript.py <url>"}))
        sys.exit(1)

    url = sys.argv[1]

    try:
        video_id = extract_video_id(url)
    except ValueError as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)

    try:
        transcript_text, lang = get_transcript(video_id)
    except RuntimeError as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)

    metadata = get_metadata(video_id)

    result = {
        "video_id": video_id,
        "url": url,
        "title": metadata["title"],
        "channel": metadata["channel"],
        "duration_seconds": metadata["duration_seconds"],
        "language": lang,
        "transcript": transcript_text,
    }

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
