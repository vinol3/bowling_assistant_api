import random
from pathlib import Path
from datetime import datetime, timezone


def analyze_video_file(video_path: Path) -> dict:
    return {
        "createdAt": datetime.now(timezone.utc).isoformat(),
        "launchAngle": round(random.uniform(-5, 10), 2),
        "impactAngle": round(random.uniform(-10, 10), 2),
        "launchSpeed": round(random.uniform(20, 35), 2),
        "impactSpeed": round(random.uniform(15, 30), 2),
        "foulLine": round(random.uniform(5, 15), 2),
        "arrows": round(random.uniform(10, 20), 2),
        "entryBoard": round(random.uniform(15, 20), 2),
        "breackpointBoard": round(random.uniform(5, 15), 2),
        "breackpointDistance": round(random.uniform(35, 45), 2),
    }
