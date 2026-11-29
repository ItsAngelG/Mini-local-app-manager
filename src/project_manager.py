from pathlib import Path

def validateProject(projectPath):
    projectPath = Path(projectPath)

    if projectPath.exists() and projectPath.is_dir() and (projectPath / "index.html").exists():
        return True
    else:
        return False
