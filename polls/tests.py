import datetime

from django.test import TestCase
from django.utils import timezone

from .models import Question


class QuestionModelTests(TestCase):
    def test_was_published_recently_with_recent_question(self):
        question = Question(
            pub_date=timezone.now() - datetime.timedelta(hours=1)
        )

        self.assertIs(question.was_published_recently(), True)

    def test_was_published_recently_with_old_question(self):
        question = Question(
            pub_date=timezone.now() - datetime.timedelta(days=1, seconds=1)
        )

        self.assertIs(question.was_published_recently(), False)

    def test_was_published_recently_with_future_question(self):
        question = Question(
            pub_date=timezone.now() + datetime.timedelta(days=1)
        )

        self.assertIs(question.was_published_recently(), False)
