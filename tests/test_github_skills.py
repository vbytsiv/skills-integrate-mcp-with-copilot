import unittest

from src.app import get_activities, signup_for_activity


class GitHubSkillsTest(unittest.TestCase):
    def test_activity_is_available_for_registration(self):
        activity = get_activities()["GitHub Skills"]
        original_participants = activity["participants"][:]
        self.addCleanup(activity["participants"].__setitem__, slice(None), original_participants)

        signup_for_activity("GitHub Skills", "student@mergington.edu")

        self.assertIn("student@mergington.edu", activity["participants"])


if __name__ == "__main__":
    unittest.main()
