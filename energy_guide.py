#!/usr/bin/env python3
"""
Energy Guide — Eastern-mysticism–style poetic CLI
Generates a short, poetic "energy guide" based on a mood keyword, date, and optional weather.

Usage:
  python energy_guide.py --mood calm --date 2025-10-22 --weather "clear" --name Mei

Outputs English text with a mystical Eastern tone.
"""
from __future__ import annotations

import argparse
import datetime
import random
import sys

# Small data palettes
ELEMENTS = [
    "Water",
    "Wood",
    "Fire",
    "Earth",
    "Metal",
]

DIRECTIONS = [
    "East",
    "South",
    "West",
    "North",
    "Center",
]

MOOD_TONICS = {
    "calm": ("soft", "a still pond reflects truth"),
    "anxious": ("bracing", "wind stirs the pines; breathe slow"),
    "sad": ("gentle", "raindrops patter; let them polish the heart"),
    "happy": ("bright", "sun warms the lacquer of a smiling bowl"),
    "angry": ("tempered", "forge your will into a single, careful strike"),
    "tired": ("restful", "lay down like moonlight on a straw mat"),
}

WEATHER_POEMS = {
    "clear": "a wide sky like a polished mirror — make a wish and set it afloat",
    "cloudy": "clouds gather like soft ink — contemplate what must remain unseen",
    "rain": "rain hums on the roof — let it wash the small anxieties from your pockets",
    "snow": "snow hushes the world — honor what silence reveals",
    "wind": "wind writes on the bamboo — yield where the script is kind",
}

TEMPLATES = [
    "Today ({date}) the {element} hums in the {direction}. {tone_cap} — {mood_line}. {advice}",
    "On {date}, under {weather_note}, the {element} of the {direction} calls. {tone_cap} — {mood_line}. {advice}",
    "{name_part} {date_short}: {tone_cap} whisper from {element} ({direction}). {mood_line}. {advice}",
]


def pick_element_from_date(date: datetime.date) -> str:
    # Simple deterministic pick: map day of month to elements
    idx = (date.day - 1) % len(ELEMENTS)
    return ELEMENTS[idx]


def pick_direction_from_date(date: datetime.date) -> str:
    idx = (date.month - 1) % len(DIRECTIONS)
    return DIRECTIONS[idx]


def mood_to_tonic(mood_keyword: str):
    key = mood_keyword.lower()
    if key in MOOD_TONICS:
        return MOOD_TONICS[key]
    # fallback: generate an adjective and short line
    adj = random.choice(["quiet", "steady", "lucid", "mellow", "seared"])
    line = f"a heart like {adj} lacquer; name it and move on"
    return adj, line


def build_advice(element: str, direction: str, mood: str, weather: str | None) -> str:
    # Small algorithm to create advice
    base = {
        "Water": "flow where there is space; small patience defeats stone",
        "Wood": "extend a friendly branch; kindness grows in shared light",
        "Fire": "focus like a single ember; tend only what warms you",
        "Earth": "return to the courtyard; small steady steps build mountains",
        "Metal": "polish intention until it sings; clarity cuts confusion",
    }[element]
    # Modify by mood
    mood = mood.lower()
    if "anx" in mood or "worr" in mood:
        base = base + "; breathe three times; one step at a time"
    if "happy" in mood or "joy" in mood:
        base = base + "; share a cup to double the warmth"
    if "tire" in mood or "sle" in mood:
        base = base + "; permit the body a slow, honest rest"
    # Weather tweak
    if weather:
        w = weather.lower()
        if w in WEATHER_POEMS:
            base = base + f" — {WEATHER_POEMS[w]}"
        else:
            base = base + f" — the sky whispers, '{weather}'"
    return base


def generate_energy_guide(mood: str, date: datetime.date, weather: str | None = None, name: str | None = None) -> str:
    element = pick_element_from_date(date)
    direction = pick_direction_from_date(date)
    tone, mood_line = mood_to_tonic(mood)
    advice = build_advice(element, direction, mood, weather)

    tmpl = random.choice(TEMPLATES)
    date_s = date.isoformat()
    date_short = date.strftime("%b %d")
    name_part = f"For {name}," if name else "A gentle note," 
    weather_note = WEATHER_POEMS.get(weather.lower(), weather) if weather else "the everyday sky"

    text = tmpl.format(
        date=date_s,
        element=element,
        direction=direction,
        tone_cap=tone.capitalize(),
        mood_line=mood_line,
        advice=advice,
        name_part=name_part,
        date_short=date_short,
        weather_note=weather_note,
    )

    # Add a short closing couplet
    couplets = [
        "Walk softly; the path remembers each footprint.",
        "Even the moon borrows light before it becomes whole.",
        "Carry one quiet intention; fold the rest into tea.",
    ]
    closing = random.choice(couplets)

    return text + "\n\n" + closing


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Energy Guide — Eastern-mystic poetic prompt generator")
    p.add_argument("--mood", required=True, help="mood keyword, e.g. calm, anxious, happy")
    p.add_argument("--date", required=False, help="date YYYY-MM-DD, default today")
    p.add_argument("--weather", required=False, help="optional short weather note, e.g. clear, rain")
    p.add_argument("--name", required=False, help="optional name to personalize")
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.date:
        try:
            date = datetime.date.fromisoformat(args.date)
        except Exception:
            print("Invalid date format. Use YYYY-MM-DD.")
            return 2
    else:
        date = datetime.date.today()

    try:
        guide = generate_energy_guide(args.mood, date, args.weather, args.name)
    except Exception as e:
        print("Error generating guide:", e)
        return 3

    print("\n=== Your Energy Guide ===\n")
    print(guide)
    print("\n— End —\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
