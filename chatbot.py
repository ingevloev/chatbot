python
import random

def get_greeting():
    greetings = ["Привет!", "Здравствуйте!", "Как дела?", "Хей!"]
    return random.choice(greetings)

def getresponse(userinput):
    responses = {
        "Как тебя зовут?": "Я ваш чат-бот! 🤖",
        "Как дела?": "У меня все отлично, а у вас?",
        "Что ты можешь сделать?": "Я могу поддерживать беседу и отвечать на вопросы!",
    }
    return responses.get(user_input, "Извините, я не понимаю.")

def main():
    print(get_greeting())
    print("Побеседуем? (для выхода введите 'exit')")
    
    while True:
        user_input = input("Вы: ")
        if user_input.lower() == 'exit':
            print("Чат-бот: Пока!")
            break
        response = getresponse(userinput)
        print(f"Чат-бот: {response}")

if name == "main":
    main()
