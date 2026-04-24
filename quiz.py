# quiz.py
from typing import List
from question import Question

class Quiz:
    def __init__(self, questions: List[Question]):
        self.questions = questions
        self.score = 0

    def start(self):
        """Запускает цикл викторины"""
        print("🚀 Начинаем викторину!")
        print("-" * 30)
        
        for question in self.questions:
            self._ask_question(question)
            
        self._show_results()

    def _ask_question(self, question: Question):
        """Задает один вопрос и обрабатывает ответ"""
        print(f"❓ {question.text}")
        
        # input() — это UI. В будущем мы вынесем это отдельно,
        # но пока оставим здесь для простоты.
        user_answer = input("👉 Ваш ответ: ")
        
        if question.check_answer(user_answer):
            print("✅ Верно!")
            self.score += 1
        else:
            print(f"❌ Неверно. Правильно: {question.correct_answer}")
        
        print("-" * 30)

    def _show_results(self):
        """Выводит итоговый счет"""
        total = len(self.questions)
        print(f"\n🏁 Викторина завершена!")
        print(f" Ваш результат: {self.score} из {total}")