import turtle
import time
import random
from tkinter import messagebox

screen = turtle.Screen()
screen.setup(960, 720)
screen.title("新能源革命")
screen.bgcolor("#E8F5E9")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()

current_energy_index = 0
current_screen = "menu"

energy_list = [
    {"name": "太阳能", "description": "太阳能是利用太阳辐射能转换为电能或热能的清洁能源", "color": "#FFD700", "icon": "☀"},
    {"name": "风能", "description": "风能是利用风力发电的可再生能源", "color": "#90EE90", "icon": "🌬"},
    {"name": "水能", "description": "水能是利用水流的动能发电的清洁能源", "color": "#87CEEB", "icon": "💧"},
    {"name": "地热能", "description": "地热能是利用地球内部热能的可再生能源", "color": "#FFA500", "icon": "🌋"},
    {"name": "生物质能", "description": "生物质能是利用有机物质转换的能源", "color": "#8B4513", "icon": "🌿"}
]

quiz_questions = [
    {"question": "太阳能属于什么类型的能源？", "options": ["A. 化石能源", "B. 新能源", "C. 核能"], "answer": "B"},
    {"question": "风能发电需要什么？", "options": ["A. 太阳光", "B. 风", "C. 水"], "answer": "B"},
    {"question": "太阳能板的主要作用是什么？", "options": ["A. 发热", "B. 发电", "C. 储水"], "answer": "B"},
    {"question": "以下哪种是新能源？", "options": ["A. 煤炭", "B. 石油", "C. 风能"], "answer": "C"},
    {"question": "发展新能源的主要目的是什么？", "options": ["A. 增加污染", "B. 保护环境", "C. 浪费资源"], "answer": "B"}
]

score = 0
correct_count = 0
medals = 0

def draw_text(text, x, y, size=20, color="#333333"):
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.write(text, align="center", font=("Arial", size, "bold"))

def draw_button(text, x, y, width, height, bg_color="#FFFFFF", text_color="#333333"):
    pen.goto(x - width/2, y - height/2)
    pen.pendown()
    pen.fillcolor(bg_color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()
    pen.penup()
    pen.goto(x, y)
    pen.color(text_color)
    pen.write(text, align="center", font=("Arial", 16, "bold"))
    pen.penup()

def clear_screen():
    pen.clear()
    screen.tracer(0)

def show_main_menu():
    global current_screen
    current_screen = "menu"
    clear_screen()
    
    draw_text("新能源革命", 0, 280, 48, "#1B5E20")
    draw_text("重庆市江北区鸿恩实验学校 四年级三班 杨丰睿", 0, 230, 16, "#2E7D32")
    draw_text("请选择功能模块：", 0, 160, 24, "#1B5E20")
    
    draw_button("1. 新能源介绍", 0, 80, 220, 55, "#81C784", "#FFFFFF")
    draw_button("2. 知识竞答", 0, 10, 220, 55, "#FFF176", "#333333")
    draw_button("3. 新能源游戏", 0, -60, 220, 55, "#FF8A65", "#FFFFFF")
    draw_button("4. 退出", 0, -130, 220, 55, "#BDBDBD", "#333333")
    
    screen.update()

def show_energy_intro():
    global current_screen
    current_screen = "intro"
    clear_screen()
    
    energy = energy_list[current_energy_index]
    
    draw_text("新能源介绍", 0, 300, 36, "#1B5E20")
    draw_text(f"{current_energy_index + 1}. {energy['name']}", 0, 250, 32, energy['color'])
    draw_text(energy['description'], 0, 180, 18, "#333333")
    
    draw_text(energy['icon'], 0, 50, 80, "black")
    draw_text(energy['name'], 0, -20, 20, "#333333")
    
    draw_button("◀ 上一个", -150, -120, 140, 50, "#64B5F6", "#FFFFFF")
    draw_button("下一个 ▶", 150, -120, 140, 50, "#64B5F6", "#FFFFFF")
    draw_button("返回菜单", 0, -200, 140, 50, "#BDBDBD", "#333333")
    
    screen.update()

def show_quiz():
    global current_screen
    current_screen = "quiz"
    clear_screen()
    
    draw_text("新能源知识竞答", 0, 320, 36, "#1B5E20")
    draw_text(f"得分：{score}", -200, 320, 20, "#D32F2F")
    draw_text(f"正确：{correct_count}", 200, 320, 20, "#388E3C")
    
    question = quiz_questions[score % len(quiz_questions)]
    draw_text(f"问题 {score + 1}：{question['question']}", 0, 260, 20, "#333333")
    
    y_pos = 180
    colors = ["#FFEBEE", "#E3F2FD", "#E8F5E9"]
    for i, option in enumerate(question['options']):
        draw_button(option, 0, y_pos, 350, 50, colors[i], "#333333")
        y_pos -= 70
    
    draw_button("返回菜单", 0, -180, 140, 50, "#BDBDBD", "#333333")
    
    screen.update()

def show_game_menu():
    global current_screen
    current_screen = "game_menu"
    clear_screen()
    
    draw_text("新能源游戏", 0, 280, 36, "#1B5E20")
    draw_text("请选择游戏：", 0, 200, 24, "#1B5E20")
    
    draw_button("1. 能源分类游戏", 0, 120, 220, 55, "#81C784", "#FFFFFF")
    draw_button("2. 太阳能行驶", 0, 50, 220, 55, "#FFF176", "#333333")
    draw_button("返回主菜单", 0, -20, 220, 55, "#BDBDBD", "#333333")
    
    screen.update()

def show_classification_game():
    global current_screen
    current_screen = "classification"
    clear_screen()
    
    draw_text("能源分类游戏", 0, 320, 36, "#1B5E20")
    draw_text("点击能源按钮查看分类", 0, 270, 18, "#333333")
    
    draw_text("新能源箱", -150, 180, 24, "#2E7D32")
    pen.goto(-220, 120)
    pen.pendown()
    pen.fillcolor("#C8E6C9")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(140)
        pen.left(90)
        pen.forward(120)
        pen.left(90)
    pen.end_fill()
    pen.penup()
    
    draw_text("常规能源箱", 150, 180, 24, "#C62828")
    pen.goto(80, 120)
    pen.pendown()
    pen.fillcolor("#FFCDD2")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(140)
        pen.left(90)
        pen.forward(120)
        pen.left(90)
    pen.end_fill()
    pen.penup()
    
    energies = ["太阳能", "风能", "水能", "煤炭", "石油", "天然气"]
    colors = ["#FFD700", "#90EE90", "#87CEEB", "#8B4513", "#333333", "#666666"]
    x_pos = -250
    y_pos = -20
    for i, energy in enumerate(energies):
        draw_button(energy, x_pos, y_pos, 120, 45, colors[i], "#FFFFFF")
        x_pos += 130
        if x_pos > 250:
            x_pos = -250
            y_pos -= 60
    
    draw_button("返回", 0, -180, 120, 50, "#BDBDBD", "#333333")
    
    screen.update()

def show_solar_car_game():
    global current_screen
    current_screen = "solar_car"
    clear_screen()
    
    draw_text("太阳能行驶游戏", 0, 320, 36, "#1B5E20")
    draw_text("点击按钮收集阳光加速！", 0, 270, 18, "#333333")
    
    draw_text("🚗", 0, 0, 80, "black")
    
    for i in range(8):
        x = random.randint(-400, 400)
        y = random.randint(-200, 100)
        draw_text("☀", x, y, 40, "#FFD700")
    
    draw_button("返回", 0, -280, 120, 50, "#BDBDBD", "#333333")
    
    screen.update()

def check_answer(answer):
    global score, correct_count, medals
    question = quiz_questions[score % len(quiz_questions)]
    if answer == question['answer']:
        score += 10
        correct_count += 1
        if medals < correct_count:
            medals = correct_count
        messagebox.showinfo("回答正确", "恭喜你，回答正确！+10分")
    else:
        messagebox.showinfo("回答错误", f"很遗憾，回答错误。正确答案是：{question['answer']}")
    
    if score < len(quiz_questions) * 10:
        show_quiz()
    else:
        messagebox.showinfo("竞答结束", f"恭喜你完成所有问题！\n总得分：{score}\n正确数：{correct_count}\n获得奖牌：{medals}")
        score = 0
        correct_count = 0
        medals = 0
        show_main_menu()

def on_click(x, y):
    global current_energy_index, score, correct_count, medals
    
    if current_screen == "menu":
        if -110 <= x <= 110 and 52 <= y <= 107:
            show_energy_intro()
        elif -110 <= x <= 110 and -17 <= y <= 38:
            show_quiz()
        elif -110 <= x <= 110 and -87 <= y <= -32:
            show_game_menu()
        elif -110 <= x <= 110 and -157 <= y <= -102:
            screen.bye()
    
    elif current_screen == "intro":
        if -220 <= x <= -80 and -145 <= y <= -95:
            current_energy_index = (current_energy_index - 1) % len(energy_list)
            show_energy_intro()
        elif 80 <= x <= 220 and -145 <= y <= -95:
            current_energy_index = (current_energy_index + 1) % len(energy_list)
            show_energy_intro()
        elif -70 <= x <= 70 and -225 <= y <= -175:
            show_main_menu()
    
    elif current_screen == "quiz":
        if -175 <= x <= 175 and 205 <= y <= 255:
            check_answer("A")
        elif -175 <= x <= 175 and 135 <= y <= 185:
            check_answer("B")
        elif -175 <= x <= 175 and 65 <= y <= 115:
            check_answer("C")
        elif -70 <= x <= 70 and -205 <= y <= -155:
            show_main_menu()
    
    elif current_screen == "game_menu":
        if -110 <= x <= 110 and 147 <= y <= 202:
            show_classification_game()
        elif -110 <= x <= 110 and 77 <= y <= 132:
            show_solar_car_game()
        elif -110 <= x <= 110 and 7 <= y <= 62:
            show_main_menu()
    
    elif current_screen == "classification":
        if -60 <= x <= 60 and -205 <= y <= -155:
            show_game_menu()
    
    elif current_screen == "solar_car":
        if -60 <= x <= 60 and -305 <= y <= -255:
            show_game_menu()

screen.onclick(on_click)

show_main_menu()
screen.mainloop()
