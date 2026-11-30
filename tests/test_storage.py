from src.storage import saveProjects

registeredProjects = {
    "My Portfolio": "test_sites/valid_site",
    "Crochet Website": "test_sites/crochet_site"
}

saveProjects(registeredProjects)

print("Projects saved!")