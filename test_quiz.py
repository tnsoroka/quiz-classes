# test_quiz.py
import pytest
from question import Question
from quiz import Quiz

class TestQuiz:

    def test_quiz_score_increases_on_correct_answer(self, monkeypatch):
        """
        Проверяем начисление очка за верный перевод EN -> RU.
        """
        # 1. Подготовка: Английский вопрос, Русский ответ
        q = Question("Apple", "Яблоко")
        quiz = Quiz([q])

        # 2. Эмуляция ввода: пользователь вводит правильный перевод
        fake_inputs = iter(["Яблоко"])
        monkeypatch.setattr('builtins.input', lambda _: next(fake_inputs))

        # 3. Запуск
        quiz.start()

        # 4. Проверка
        assert quiz.score == 1, f"Ожидали 1 очко, получили {quiz.score}"

    def test_quiz_score_stays_zero_on_wrong_answer(self, monkeypatch):
        """
        Проверяем, что за ошибку очки не начисляются.
        """
        # 1. Подготовка: то же направление EN -> RU
        q = Question("Apple", "Яблоко")
        quiz = Quiz([q])

        # 2. Эмуляция ввода: пользователь ошибается
        fake_inputs = iter(["Груша"])
        monkeypatch.setattr('builtins.input', lambda _: next(fake_inputs))

        # 3. Запуск
        quiz.start()

        # 4. Проверка
        assert quiz.score == 0, f"Ожидали 0 очков, получили {quiz.score}"