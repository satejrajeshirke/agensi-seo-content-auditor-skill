import unittest
from scripts.auditor import audit_markdown


class TestSEOAuditorSkill(unittest.TestCase):
    def test_audit_markdown(self):
        res = audit_markdown("# FastAPI Guide\nBuild fast APIs with Python.", ["FastAPI", "Docker"])
        self.assertTrue(res["has_h1"])
        self.assertEqual(res["found_keywords"], ["FastAPI"])
        self.assertEqual(res["missing_keywords"], ["Docker"])


if __name__ == "__main__":
    unittest.main()
