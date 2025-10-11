from django.test import TestCase
from django.urls import reverse
from .models import Question
from django.utils import timezone

# Create your tests here.


class PollsAppTests(TestCase):
    def test_polls(self):
        response = self.client.get(reverse("pollsApp:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "polls")

    def test_question(self):
        timeNow = timezone.now()
        question = Question.objects.create(question_text="Test?", pub_date=timeNow)
        self.assertEqual(question.question_text, "Test?")
        self.assertEqual(question.pub_date, timeNow)
