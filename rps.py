import random
from datetime import datetime

class Player:
    
    def __init__(self, name):
        self.name = name
        self.score = 0
        
    def add_point(self):
        self.score += 1

class Game:
    
    def __init__(self, target_score = 5):    
        self.player = Player('Игрок')
        self.computer = Player('Компьютер')
        self.rounds = 0
        
        self.target_score = target_score
        
        self.rules = {
            'камень': ['ножницы', 'ящерица'],
            'бумага': ['камень', 'спок'],
            'ножницы': ['бумага', 'ящерица'],
            'ящерица': ['бумага', 'спок'],
            'спок': ['ножницы', 'камень']
        }
        
        self.choices = list(self.rules.keys())
        
    def show_rules(self):
        print(f"""
            Правила игры:
            Каждый раунд ты выбираешь один из пяти предметов, каждый из них контрит два других предмета, но и его контрят два.
            Задача игры выиграть {self.target_score} очков против компьютера. Вот список предметов:
              
            - Камень разбивает ножницы и давит ящерицу.
            - Бумага накрывает камень и подставляет Спока.
            - Ножницы режут бумагу и обезглавливают ящерицу.
            - Ящерица ест бумагу и травит Спока.
            - Спок ломает ножницы и испаряет камень.
            """)
    
    def get_winner(self, user_choice, pc_choice):
        
        if user_choice == pc_choice:
            print('Ничья! Никто не получает очков!')
            return
        
        beats = self.rules[user_choice]
        
        if pc_choice in beats:
            print('Игрок победил!')
            self.player.add_point()
        else:
            print('Победил компьютер')
            self.computer.add_point()
    
    def play_round(self,):
        self.rounds += 1
        while True:   
                user_data = input(f'Выбирай чем ходить: {' | '.join(self.choices)}: ').lower()
                if user_data not in self.choices:
                    print('Неправильный ввод!')
                else:
                    pc_data = random.choice(self.choices)
                    print(f'Компьютер выбрал {pc_data}\n')
                    self.get_winner(user_data, pc_data)
                    break

    def start_game(self):
        print(f'\nДобро пожаловать в игру! Играем до {self.target_score} побед!')
        
        while self.player.score < self.target_score and self.computer.score < self.target_score:
            print(f"""
            Текущий счёт
            Игрок: {self.player.score}
            Компьютер: {self.computer.score}
            """)
            self.play_round()
        
        if self.player.score == self.target_score:
            print(f'Ты победил компьютер за {self.rounds} ходов!\n')
            while True:
                save = input('Хочешь сохранить свою победу? (y/n)')
                if save.lower() == 'y':
                    self.save_game()
                    break
                elif save.lower() == 'n':
                    break
                else:
                    print('Неверный ввод! Напиши y или n')
        else:
            print(f'Ты проиграл. Компьютер победил тебя за {self.rounds} ходов\n')
    
    def save_game(self):
        now = datetime.now().strftime("%d.%m.%Y %H:%M")
        with open ('savegame.txt', 'a', encoding='utf-8') as file:
            file.write(f'{now} - Игрок победил компьютер за {self.rounds} ходов!\n')
    
    def show_won_games(self):
        try:
            with open ('savegame.txt', 'r', encoding='UTF-8') as file:
                content = file.readlines()
                if not content:
                    print('У тебя ещё нет сохраненных побед!')
                else:
                    for line in content:
                        print(f'{line.strip()}\n')
        except FileNotFoundError:
            print('\nФайл не найден! Создан новый файл')
                    
while True: 
    try:
        user_data = int(input("""
        Добро пожаловать в игру Камень, ножницы, бумага, ящерица, Спок
        Выберите действие:
        1. Начать игру
        2. Правила игры.
        3. Посмотреть победные игры
        4. Выход
        """))
    except ValueError:
        print('Неверный ввод! Выбери число!')
    
    if user_data == 1:
        rps = Game()
        rps.start_game()
    elif user_data == 2:
        Game().show_rules()
    elif user_data == 3:
        Game().show_won_games()
    elif user_data == 4:
        break
    else:
        print('Неверный ввод! Вводи от 1 до 4!')
    
