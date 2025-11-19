import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Question, Answer


class QuestionAPITestCase(APITestCase):

    def setUp(self):
        self.question = Question.objects.create(text="Test question?")
        self.answer = Answer.objects.create(
            question=self.question,
            text="Test answer"
        )

    def test_get_questions_list(self):
        url = reverse('question-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_question(self):
        url = reverse('question-list')
        data = {'text': 'New test question?'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Question.objects.count(), 2)

    def test_create_question_empty_text(self):
        url = reverse('question-list')
        data = {'text': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_question_detail(self):
        url = reverse('question-detail', kwargs={'pk': self.question.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['text'], self.question.text)
        self.assertEqual(len(response.data['answers']), 1)

    def test_delete_question(self):
        url = reverse('question-detail', kwargs={'pk': self.question.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Question.objects.count(), 0)
        # Проверяем каскадное удаление ответов
        self.assertEqual(Answer.objects.count(), 0)

    def test_create_answer(self):
        url = reverse('question-answers', kwargs={'pk': self.question.pk})
        data = {'text': 'New test answer'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(self.question.answers.count(), 2)

    def test_create_answer_empty_text(self):
        url = reverse('question-answers', kwargs={'pk': self.question.pk})
        data = {'text': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class AnswerAPITestCase(APITestCase):

    def setUp(self):
        self.question = Question.objects.create(text="Test question?")
        self.answer = Answer.objects.create(
            question=self.question,
            text="Test answer"
        )

    def test_get_answer_detail(self):
        url = reverse('answer-detail', kwargs={'pk': self.answer.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['text'], self.answer.text)

    def test_delete_answer(self):
        url = reverse('answer-detail', kwargs={'pk': self.answer.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Answer.objects.count(), 0)
