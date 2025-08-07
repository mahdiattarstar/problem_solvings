def quiz1(score,quiz):
    for question,options in quiz.items():
        print(question)
        for opetion in options['options']:
            print(opetion)
        user=input('choose (A,B,C,D: )').upper()
        if user==options['answer']:
            print('its right')
            score+=1
        else:
            print(f'the answer was {options ['answer']}')
    print(f'your score is{score} / {len(quiz)}')
        
        
    

quiz = {
    "What is the capital of France?": {
        "options": ["A) London", "B) Paris", "C) Rome", "D) Madrid"],
        "answer": "B"
    },
    "Which planet is known as the Red Planet?": {
        "options": ["A) Earth", "B) Venus", "C) Mars", "D) Jupiter"],
        "answer": "C"
    },
    "Who wrote 'To Kill a Mockingbird'?": {
        "options": ["A) Harper Lee", "B) Ernest Hemingway", "C) J.K. Rowling", "D) Jane Austen"],
        "answer": "A"
    }
}

score=0
quiz1(score,quiz)



