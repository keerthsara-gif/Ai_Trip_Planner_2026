"""Utility helpers for building itineraries."""
from typing import List, Dict


def format_day(day_num: int, activities: List[Dict]) -> str:
    lines = [f"Day {day_num}:"]
    for a in activities:
        lines.append(f" - {a.get('time','')}: {a.get('activity')}")
    return "\n".join(lines)


def format_itinerary(itinerary: List[Dict]) -> str:
    return "\n\n".join(format_day(i+1, d.get('activities', [])) for i,d in enumerate(itinerary))
