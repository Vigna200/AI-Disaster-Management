import re


def infer_disaster_type(report: str) -> str:
    lowered = report.lower()
    disaster_keywords = {
        "flood": ["flood", "waterlogging", "inundated", "river overflow"],
        "earthquake": ["earthquake", "tremor", "building collapse"],
        "fire": ["fire", "wildfire", "smoke", "burning"],
        "cyclone": ["cyclone", "hurricane", "storm", "landfall"],
        "landslide": ["landslide", "mudslide"],
    }
    for disaster_type, keywords in disaster_keywords.items():
        if any(keyword in lowered for keyword in keywords):
            return disaster_type
    return "general"


def estimate_people(report: str) -> int:
    numbers = [int(match) for match in re.findall(r"\b\d+\b", report)]
    return max(numbers) if numbers else 50


def infer_severity(report: str, affected: int) -> str:
    lowered = report.lower()
    if affected >= 1000 or any(word in lowered for word in ["massive", "collapsed", "critical"]):
        return "critical"
    if affected >= 250 or any(word in lowered for word in ["severe", "trapped", "evacuation"]):
        return "high"
    if affected >= 50 or any(word in lowered for word in ["moderate", "blocked", "injured"]):
        return "medium"
    return "low"


def infer_location(report: str) -> str | None:
    match = re.search(r"\bin\s+([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)*)", report)
    return match.group(1) if match else None

