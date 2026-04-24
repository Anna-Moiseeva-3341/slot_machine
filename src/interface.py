from visual import add_node_and_edges, print_tree_structure
from avl_tree import insert, higher_scores, find_score, score_in_tree

def check_answer(text):
    text = text.lower().strip()
    while text not in ['да', 'нет']:
        text = input("Пожалуйста, ответьте 'да' или 'нет': ").lower().strip()
    return text == 'да'

def run_interface():
    root = None
    print("\nДобро пожаловать в игровой автомат 'Eturbo'!")
    
    while True:
        print("\nВыберите действие:")
        print("1. Закончить игру (ввести результат)")
        print("2. Показать всю таблицу рекордов")
        print("3. Выйти")
        
        choice = input("\nВаш выбор (1-3): ")
        
        if choice == '1':
            try:
                score = int(input("Введите ваш результат: "))
                if score < 0:
                    print("Ошибка: результат не может быть отрицательным.")
                    continue
                print(f"\nВаш результат: {score}")
                if not root:
                    print("В таблице рекордов пока нет результатов.")
                elif score_in_tree(root, score):
                    print("Такой результат уже был!")
                else:
                    closest = find_score(root, score)
                    print("Такого результата еще не было.")
                    if closest:
                        print(f"Ближайший результат: {closest}")
                
                if check_answer(input("\nХотите посмотреть результаты выше вашего? (да/нет): ")):
                    results = []
                    higher_scores(root, score, results)
                    if results:
                        print("Результаты выше вашего:")
                        print(*sorted(results))
                    else:
                        print("Нет результатов выше вашего!")

                if check_answer(input("\nХотите добавить свой результат в таблицу рекордов? (да/нет): ")):
                    if score_in_tree(root, score):
                        print("Этот результат уже есть в таблице!")
                    else:
                        root = insert(root, score)
                        print("Результат успешно добавлен!")
                
            except ValueError:
                print("Ошибка: введите корректное число.")
                
        elif choice == '2':
            if not root:
                print("Таблица рекордов пуста.")
            else:
                print_tree_structure(root)
                results = []
                higher_scores(root, float('-inf'), results)
                print("\nСписок всех результатов:")
                print(*sorted(results))
                
        elif choice == '3':
            print("\nСпасибо за игру! До свидания!")
            break
            
        else:
            print("Некорректный выбор. Пожалуйста, выберите 1-3.")