# question.py

class Question:
    def __init__(self, text: str, correct_answer: str):
        self.text = text
        self.correct_answer = correct_answer

    def check_answer(self, user_answer: str) -> bool:
        """
        Проверяет ответ пользователя.
        Игнорирует регистр и лишние пробелы по краям.
        """
        return (
            user_answer.strip().lower() 
            == self.correct_answer.strip().lower()
        )

    def __repr__(self) -> str:
        return f"Question(text='{self.text}', correct_answer='{self.correct_answer}')"