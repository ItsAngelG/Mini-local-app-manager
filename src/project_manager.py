from pathlib import Path

def validateProject(projectPath):
    projectPath = Path(projectPath)

    if projectPath.exists() and projectPath.is_dir() and (projectPath / "index.html").exists():
        return True
    else:
        return False

def registerProject(projectName, projectPath, registeredProjects):
    if validateProject(projectPath):
        if projectName not in registeredProjects:
            registeredProjects[projectName] = projectPath
            return True
        else:
            return False
    else:
        return False
       