# main.py
from quiz import Quiz
from question import Question

def main():
    # 1. Создаем вопросы вручную (позже это сделает Repository)
    questions = [
        Question("Как переводится 'Apple'?", "Яблоко"),
        Question("Как переводится 'Dog'?", "Собака"),
        Question("Как переводится 'House'?", "Дом"),
    ]

    # 2. Создаем викторину
    game = Quiz(questions)

    # 3. Запускаем
    game.start()

if __name__ == "__main__":
    main()