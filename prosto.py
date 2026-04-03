import pgzrun
import random

# 1. Исправлено WIGHT -> WIDTH
WIDTH = 800
HEIGHT = 600
TITLE = "Цитаты"

quotes = [
    "Плато заканчивается прорывом.",
    "Удача — это наполнитель, а подарок — умения.",
    "Не бойся быть собой.",
    "Идеи приходят в тишине. На закате. У гаражей.",
    "Слово — не пустой звук. Если дал — сдержи.",
    "Подарок без наполнителя разобьётся.",
    "Не надо ждать понедельника. Надо делать.",
    "Ошибки — это опыт. Опыт — это защита.",
    "Картину не придумать под давлением. Она приходит сама.",
    "Не бойся пустоты. Это просто плато"
]

quote = random.choice(quotes)
# Кнопка (x, y, ширина, высота)
button = Rect((400, 500), (200, 50)) 
color_button = (33, 33, 33)

def draw():
    screen.clear()
    screen.fill((253, 245, 230))
    # Выводим цитату по центру экрана
    screen.draw.text(quote, center=(WIDTH//2, HEIGHT//2), color=color_button, fontsize=30)
    
    # 2. Исправлено filed_rect -> filled_rect
    screen.draw.filled_rect(button, (33, 33, 33))
    screen.draw.text("Дальше", center=button.center, color=(253, 245, 230), fontsize=25)

# 3. Для одиночного клика используем on_mouse_down вместо update
def on_mouse_down(pos):
    global quote
    if button.collidepoint(pos):
        quote = random.choice(quotes)

# 4. Добавлен параметр pos
def on_mouse_move(pos):
    global color_button
    if button.collidepoint(pos):
        color_button = (65, 105, 225) # Королевский синий
    else:
        color_button = (33, 33, 33) # Светло-голубой

pgzrun.go()
