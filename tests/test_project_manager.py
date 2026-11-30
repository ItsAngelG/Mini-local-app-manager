import unittest
import tempfile
from pathlib import Path
from src.project_manager import validateProject, registerProject

class ProjectManagerTests(unittest.TestCase):
    
    def setUp(self):
        self.testDirectory = tempfile.TemporaryDirectory()
        self.testPath = Path(self.testDirectory.name)
    
        self.validSite = self.testPath / "valid_site"
        self.invalidSite = self.testPath / "invalid_site"

        self.validSite.mkdir()
        self.invalidSite.mkdir()

        (self.validSite / "index.html").touch()

        self.registeredProjects = {}

    def tearDown(self):
        self.testDirectory.cleanup()

    def testValidProject(self):
        self.assertTrue(validateProject(self.validSite))

    def testInvalidProject(self):
        self.assertFalse(validateProject(self.invalidSite))

    def testRegisterProject(self):
        result = registerProject(
            "My Portfolio",
            self.validSite,
            self.registeredProjects
        )

        self.assertTrue(result)
        self.assertIn("My Portfolio", self.registeredProjects)
        self.assertEqual(
            self.registeredProjects["My Portfolio"],
            self.validSite
        )

    def testRejectInvalidProject(self):
        result = registerProject(
            "Broken Site",
            self.invalidSite,
            self.registeredProjects
        )

        self.assertFalse(result)
        self.assertNotIn("Broken Site", self.registeredProjects)

    def testRejectDuplicateProjectName(self):
        registerProject(
            "My Portfolio",
            self.validSite,
            self.registeredProjects
        )

        result = registerProject(
            "My Portfolio",
            self.validSite,
            self.registeredProjects
        )

        self.assertFalse(result)
        self.assertEqual(len(self.registeredProjects), 1)


if __name__ == "__main__":
    unittest.main()