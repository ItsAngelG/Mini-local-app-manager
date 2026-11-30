import json
from pathlib import Path

def saveProjects(registeredProjects):
    dataPath = Path(__file__).parent.parent / "data" / "projects.json"

    with dataPath.open("w") as file:
        json.dump(registeredProjects, file, indent=4)

    