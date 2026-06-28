import unittest

from src.resume_analysis import analyze_resume, generate_recruiter_summary


class ResumeAnalysisTests(unittest.TestCase):
    def test_recruiter_summary_contains_core_metrics(self):
        sample_resume = """
        John Doe
        john.doe@example.com
        +1 555 123 4567

        Summary
        Experienced software engineer with expertise in Python, SQL, and AWS.

        Skills
        Python, SQL, AWS, Docker

        Experience
        Worked as a backend developer for 3 years at Tech Corp.
        """

        analysis = analyze_resume(sample_resume, target_role="Software Engineer")
        summary = generate_recruiter_summary(analysis)

        self.assertIn("ATS", summary)
        self.assertIn("role match", summary.lower())
        self.assertIn("skills", summary.lower())


if __name__ == "__main__":
    unittest.main()
