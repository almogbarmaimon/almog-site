#!/usr/bin/env python3
"""Fetch a YouTube transcript with timestamps. No API key, no account.

Usage:
  python3 get_transcript.py <youtube-url-or-id> [--lang he,en] [--out FILE]
By default it uses the language spoken in the video (not a translation).

Output: a header (video id, language, link format) and one line per caption:
  [MM:SS] text   (t=SECONDS)
Uses the open-source youtube-transcript-api package (pip install youtube-transcript-api).
Read-only: it only downloads public captions; it sends nothing anywhere else.
"""
import argparse
import re
import sys

ID_RE = re.compile(r"(?:v=|/shorts/|/live/|/embed/|youtu\.be/)([A-Za-z0-9_-]{11})")


def video_id(arg):
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", arg):
        return arg
    m = ID_RE.search(arg)
    if not m:
        sys.exit("ERROR: could not find a YouTube video id in: " + arg)
    return m.group(1)


def stamp(sec):
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def fetch(vid, langs):
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        sys.exit("ERROR: missing package. Run: pip3 install youtube-transcript-api")
    api = YouTubeTranscriptApi()
    listing = api.list(vid)
    if not langs:
        # Default: the language actually spoken. YouTube's auto captions are in
        # the spoken language, so use that, preferring a manual one in the same language.
        spoken = [t for t in listing if t.is_generated]
        if spoken:
            code = spoken[0].language_code
            try:
                t = listing.find_manually_created_transcript([code])
            except Exception:
                t = spoken[0]
            return t.language_code, t.is_generated, t.fetch()
        langs = ["he", "iw", "en"]
    # Prefer a manual transcript in a wanted language, then an auto one, then anything.
    for finder in (listing.find_manually_created_transcript, listing.find_generated_transcript):
        try:
            t = finder(langs)
            return t.language_code, t.is_generated, t.fetch()
        except Exception:
            pass
    for t in listing:
        return t.language_code, t.is_generated, t.fetch()
    sys.exit("ERROR: this video has no captions at all.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--lang", default="", help="caption languages to prefer, e.g. he,en (default: the spoken language)")
    p.add_argument("--out")
    a = p.parse_args()

    vid = video_id(a.video)
    try:
        lang, generated, snippets = fetch(vid, [x.strip() for x in a.lang.split(",") if x.strip()])
    except SystemExit:
        raise
    except Exception as e:
        sys.exit(f"ERROR: could not fetch transcript ({type(e).__name__}): {e}")

    lines = [
        f"VIDEO_ID: {vid}",
        f"LANGUAGE: {lang} ({'auto-generated' if generated else 'manual'})",
        f"LINK_FORMAT: https://www.youtube.com/watch?v={vid}&t=<SECONDS>s",
        "",
    ]
    for s in snippets:
        text = " ".join(s.text.split())
        if text:
            lines.append(f"[{stamp(s.start)}] {text}   (t={int(s.start)})")
    out = "\n".join(lines) + "\n"

    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Saved {len(lines) - 4} lines to {a.out}")
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
