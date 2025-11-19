import logging
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Question, Answer
from .serializers import (
    QuestionSerializer,
    QuestionCreateSerializer,
    AnswerSerializer,
    AnswerCreateSerializer
)

logger = logging.getLogger(__name__)


class QuestionViewSet(viewsets.ViewSet):
    """
    ViewSet для работы с вопросами
    """

    def list(self, request):
        """GET /questions/ - список всех вопросов"""
        logger.info("Получение списка всех вопросов")
        questions = Question.objects.all()
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

    def create(self, request):
        """POST /questions/ - создать новый вопрос"""
        logger.info("Создание нового вопроса")
        serializer = QuestionCreateSerializer(data=request.data)

        if serializer.is_valid():
            question = serializer.save()
            logger.info(f"Создан вопрос с ID: {question.id}")
            return Response(
                QuestionSerializer(question).data,
                status=status.HTTP_201_CREATED
            )

        logger.warning(
            f"Ошибка валидации при создании вопроса: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, pk=None):
        """GET /questions/{id} - получить вопрос и все ответы на него"""
        logger.info(f"Получение вопроса с ID: {pk}")
        question = get_object_or_404(Question, pk=pk)
        serializer = QuestionSerializer(question)
        return Response(serializer.data)

    def destroy(self, request, pk=None):
        """DELETE /questions/{id} - удалить вопрос (вместе с ответами)"""
        logger.info(f"Удаление вопроса с ID: {pk}")
        question = get_object_or_404(Question, pk=pk)
        question.delete()
        logger.info(f"Вопрос с ID: {pk} удален")
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=['post'])
    def answers(self, request, pk=None):
        """POST /questions/{id}/answers/ - добавить ответ к вопросу"""
        logger.info(f"Добавление ответа к вопросу с ID: {pk}")
        question = get_object_or_404(Question, pk=pk)

        serializer = AnswerCreateSerializer(data=request.data)
        if serializer.is_valid():
            answer = Answer.objects.create(
                question=question,
                text=serializer.validated_data['text']
            )
            logger.info(f"Создан ответ с ID: {answer.id} для вопроса {pk}")
            return Response(
                AnswerSerializer(answer).data,
                status=status.HTTP_201_CREATED
            )

        logger.warning(
            f"Ошибка валидации при создании ответа: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AnswerViewSet(viewsets.ViewSet):
    """
    ViewSet для работы с ответами
    """

    def retrieve(self, request, pk=None):
        """GET /answers/{id} - получить конкретный ответ"""
        logger.info(f"Получение ответа с ID: {pk}")
        answer = get_object_or_404(Answer, pk=pk)
        serializer = AnswerSerializer(answer)
        return Response(serializer.data)

    def destroy(self, request, pk=None):
        """DELETE /answers/{id} - удалить ответ"""
        logger.info(f"Удаление ответа с ID: {pk}")
        answer = get_object_or_404(Answer, pk=pk)
        answer.delete()
        logger.info(f"Ответ с ID: {pk} удален")
        return Response(status=status.HTTP_204_NO_CONTENT)
