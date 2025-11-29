from django.test import TestCase
from .scoring import calculate_score, detect_cycle

class ScoringTests(TestCase):
    def test_basic_scoring_outputs_number_and_explanation(self):
        t = {"title": "A", "due_date": "2099-01-01", "estimated_hours": 2, "importance": 7, "dependencies": []}
        score, explanation = calculate_score(t, [t])
        self.assertIsInstance(score, float)
        self.assertIn("importance", explanation)

    def test_overdue_increases_urgency(self):
        t = {"title": "Overdue", "due_date": "2000-01-01", "estimated_hours": 5, "importance": 5, "dependencies": []}
        score_overdue, _ = calculate_score(t, [t])
        t2 = {"title": "Future", "due_date": "2099-01-01", "estimated_hours": 5, "importance": 5, "dependencies": []}
        score_future, _ = calculate_score(t2, [t2])
        self.assertGreater(score_overdue, score_future)

    def test_cycle_detection(self):
        tasks = [
            {"id": 0, "title": "A", "dependencies": [1]},
            {"id": 1, "title": "B", "dependencies": [0]},
        ]
        self.assertTrue(detect_cycle(tasks))
