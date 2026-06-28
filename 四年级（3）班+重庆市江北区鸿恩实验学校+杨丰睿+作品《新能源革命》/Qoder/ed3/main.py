import turtle
import time
import random

screen = turtle.Screen()
screen.setup(1000, 750)
screen.title("未来的能源")
screen.bgcolor("#87CEEB")
screen.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

menu_buttons = []

def draw_button(x, y, width, height, text, color, callback):
    button = turtle.Turtle()
    button.speed(0)
    button.hideturtle()
    button.penup()
    button.goto(x - width/2, y - height/2)
    button.color(color)
    button.begin_fill()
    for _ in range(2):
        button.forward(width)
        button.left(90)
        button.forward(height)
        button.left(90)
    button.end_fill()
    
    button.penup()
    button.goto(x, y - 10)
    button.color("white")
    button.write(text, align="center", font=("Comic Sans MS", 18, "bold"))
    
    button.onclick(lambda x, y: callback())
    menu_buttons.append(button)
    
    return button

def clear_menu_buttons():
    for button in menu_buttons:
        button.clear()
        button.hideturtle()
    menu_buttons.clear()

def draw_title(text):
    pen.clear()
    pen.penup()
    pen.goto(0, 280)
    pen.color("#FF1493")
    pen.write(text, align="center", font=("Comic Sans MS", 36, "bold"))
    screen.update()

def draw_text(text, y_pos, color="#333333", size=20):
    pen.penup()
    pen.goto(0, y_pos)
    pen.color(color)
    pen.write(text, align="center", font=("Comic Sans MS", size, "normal"))
    screen.update()

def create_clouds():
    for _ in range(5):
        x = random.randint(-400, 400)
        y = random.randint(100, 250)
        size = random.randint(30, 50)
        clouds.append(draw_cloud(x, y, size))

def draw_star(x, y, size, color):
    star = turtle.Turtle()
    star.speed(0)
    star.hideturtle()
    star.penup()
    star.goto(x, y)
    star.color(color)
    star.begin_fill()
    for _ in range(5):
        star.forward(size)
        star.right(144)
    star.end_fill()
    return star

def draw_cloud(x, y, size):
    cloud = turtle.Turtle()
    cloud.speed(0)
    cloud.hideturtle()
    cloud.penup()
    cloud.goto(x, y)
    cloud.color("white")
    cloud.begin_fill()
    cloud.circle(size)
    cloud.end_fill()
    cloud.penup()
    cloud.goto(x + size, y + size//2)
    cloud.begin_fill()
    cloud.circle(size * 0.8)
    cloud.end_fill()
    cloud.penup()
    cloud.goto(x - size, y + size//2)
    cloud.begin_fill()
    cloud.circle(size * 0.8)
    cloud.end_fill()
    return cloud

def animate_energy(t):
    for _ in range(36):
        t.right(10)
        screen.update()
        time.sleep(0.01)
    for _ in range(36):
        t.left(10)
        screen.update()
        time.sleep(0.01)

def draw_solar(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.color("#FFD700")
    t.goto(0, -280)
    t.begin_fill()
    t.circle(60 * scale)
    t.end_fill()
    
    for i in range(12):
        t.penup()
        t.goto(0, -280)
        t.setheading(i * 30)
        t.pendown()
        t.forward(80 * scale)
        t.backward(80 * scale)
    
    return t

def draw_solar_on_turtle(t, scale=1.0):
    t.color("#FFD700")
    t.begin_fill()
    t.circle(60 * scale)
    t.end_fill()
    
    for i in range(12):
        t.penup()
        t.setheading(i * 30)
        t.pendown()
        t.forward(80 * scale)
        t.backward(80 * scale)
    
    t.penup()

def draw_wind(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.goto(0, -300)
    t.color("#32CD32")
    t.pendown()
    t.width(5 * scale)
    t.goto(0, -200)
    t.width(3 * scale)
    
    for i in range(3):
        t.penup()
        t.goto(0, -200)
        t.setheading(i * 120)
        t.pendown()
        t.forward(50 * scale)
        t.backward(50 * scale)
    
    return t

def draw_wind_on_turtle(t, scale=1.0):
    t.color("#32CD32")
    t.pendown()
    t.width(5 * scale)
    t.goto(t.xcor(), t.ycor() + 100)
    t.width(3 * scale)
    
    for i in range(3):
        t.penup()
        t.goto(t.xcor(), t.ycor() - 100)
        t.setheading(i * 120)
        t.pendown()
        t.forward(50 * scale)
        t.backward(50 * scale)
    
    t.penup()

def draw_water(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.color("#1E90FF")
    t.goto(-50 * scale, -280)
    t.begin_fill()
    t.pendown()
    t.circle(50 * scale, 180)
    t.goto(50 * scale, -280)
    t.circle(50 * scale, 180)
    t.end_fill()
    return t

def draw_water_on_turtle(t, scale=1.0):
    t.color("#1E90FF")
    t.begin_fill()
    t.pendown()
    t.circle(50 * scale, 180)
    t.goto(t.xcor() + 100 * scale, t.ycor())
    t.circle(50 * scale, 180)
    t.end_fill()
    t.penup()

def draw_bio(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.color("#FF8C00")
    t.goto(0, -280)
    t.begin_fill()
    t.pendown()
    t.setheading(90)
    for _ in range(2):
        t.forward(80 * scale)
        t.right(60)
        t.forward(80 * scale)
        t.right(120)
    t.end_fill()
    return t

def draw_bio_on_turtle(t, scale=1.0):
    t.color("#FF8C00")
    t.begin_fill()
    t.pendown()
    t.setheading(90)
    for _ in range(2):
        t.forward(80 * scale)
        t.right(60)
        t.forward(80 * scale)
        t.right(120)
    t.end_fill()
    t.penup()

def draw_coal(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.color("#2F4F4F")
    t.goto(-30 * scale, -80)
    t.begin_fill()
    t.pendown()
    for _ in range(6):
        t.forward(60 * scale)
        t.right(60)
    t.end_fill()
    return t

def draw_coal_on_turtle(t, scale=1.0):
    t.color("#2F4F4F")
    t.begin_fill()
    t.pendown()
    for _ in range(6):
        t.forward(60 * scale)
        t.right(60)
    t.end_fill()
    t.penup()

def draw_oil(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.color("#8B4513")
    t.goto(0, -100)
    t.begin_fill()
    t.pendown()
    t.circle(40 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(0, -100 + 40 * scale)
    t.pendown()
    t.circle(15 * scale)
    
    return t

def draw_oil_on_turtle(t, scale=1.0):
    t.color("#8B4513")
    t.begin_fill()
    t.pendown()
    t.circle(40 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(t.xcor(), t.ycor() + 40 * scale)
    t.pendown()
    t.circle(15 * scale)
    
    t.penup()

def draw_gas(scale=1.0):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.color("#708090")
    t.goto(-20 * scale, -90)
    t.begin_fill()
    t.pendown()
    t.circle(20 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(20 * scale, -90)
    t.begin_fill()
    t.pendown()
    t.circle(20 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(0, -90 + 20 * scale)
    t.begin_fill()
    t.pendown()
    t.circle(20 * scale)
    t.end_fill()
    
    return t

def draw_gas_on_turtle(t, scale=1.0):
    t.color("#708090")
    t.begin_fill()
    t.pendown()
    t.circle(20 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(t.xcor() + 40 * scale, t.ycor())
    t.begin_fill()
    t.pendown()
    t.circle(20 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(t.xcor() - 20 * scale, t.ycor() + 20 * scale)
    t.begin_fill()
    t.pendown()
    t.circle(20 * scale)
    t.end_fill()
    
    t.penup()

def draw_nuclear_on_turtle(t, scale=1.0):
    t.color("#9370DB")
    t.begin_fill()
    t.pendown()
    t.circle(50 * scale)
    t.end_fill()
    
    t.penup()
    t.goto(t.xcor(), t.ycor() + 50 * scale)
    t.pendown()
    t.circle(30 * scale)
    
    t.penup()
    t.goto(t.xcor(), t.ycor() + 30 * scale)
    t.pendown()
    t.circle(10 * scale)
    
    t.penup()

energy_list = [
    {"name": "太阳能", "color": "#FFD700", "type": "solar", "desc": "来自太阳的清洁能源"},
    {"name": "风能", "color": "#32CD32", "type": "wind", "desc": "利用风力发电"},
    {"name": "水能", "color": "#1E90FF", "type": "water", "desc": "利用水力发电"},
    {"name": "生物质能", "color": "#FF8C00", "type": "bio", "desc": "有机物质转化的能源"}
]

new_energy_intro = [
    "新能源指传统能源之外的各种能源形式",
    "包括太阳能、风能、水能、生物质能、地热能、海洋能及氢能",
    "具有可再生性、清洁环保性及分布广泛性",
    "对环境友好，能够有效减少温室气体排放",
    "有助于缓解能源短缺问题，是未来能源发展的重要方向"
]

current_energy_index = 0

def show_energy_intro():
    global current_energy_turtle, label_turtle, new_box_turtle, old_box_turtle, current_game_item, intro_turtles
    
    clear_stars()
    clear_menu_buttons()
    
    for t in intro_turtles:
        t.clear()
        t.hideturtle()
    intro_turtles.clear()
    
    if current_energy_turtle:
        current_energy_turtle.hideturtle()
        current_energy_turtle.clear()
        current_energy_turtle = None
    
    if label_turtle:
        label_turtle.clear()
        label_turtle = None
    
    if new_box_turtle:
        new_box_turtle.clear()
        new_box_turtle = None
    
    if old_box_turtle:
        old_box_turtle.clear()
        old_box_turtle = None
    
    current_game_item = 0
    
    pen.clear()
    draw_title("新能源介绍")
    
    for i, energy in enumerate(energy_list):
        t = turtle.Turtle()
        t.speed(0)
        t.hideturtle()
        t.penup()
        intro_turtles.append(t)
        
        if energy["type"] == "solar":
            x, y = -300, 150
            t.color("#FFD700")
            t.goto(x, y)
            t.begin_fill()
            t.circle(40)
            t.end_fill()
            
            for j in range(12):
                t.penup()
                t.goto(x, y)
                t.setheading(j * 30)
                t.pendown()
                t.forward(50)
                t.backward(50)
            
            t.penup()
            t.goto(x, y - 80)
            t.color(energy["color"])
            t.write(energy["name"], align="center", font=("Comic Sans MS", 18, "bold"))
            
            t.goto(x, y - 110)
            t.color("#333333")
            t.write(energy["desc"], align="center", font=("Comic Sans MS", 14, "normal"))
            
        elif energy["type"] == "wind":
            x, y = -100, 120
            t.color("#32CD32")
            t.goto(x, y)
            t.pendown()
            t.width(4)
            t.goto(x, y + 80)
            t.width(2)
            
            for j in range(3):
                t.penup()
                t.goto(x, y + 80)
                t.setheading(j * 120)
                t.pendown()
                t.forward(40)
                t.backward(40)
            
            t.penup()
            t.goto(x, 150 - 80)
            t.color(energy["color"])
            t.write(energy["name"], align="center", font=("Comic Sans MS", 18, "bold"))
            
            t.goto(x, 150 - 110)
            t.color("#333333")
            t.write(energy["desc"], align="center", font=("Comic Sans MS", 14, "normal"))
            
        elif energy["type"] == "water":
            x, y = 100, 180
            t.color("#1E90FF")
            t.goto(x - 40, y)
            t.begin_fill()
            t.pendown()
            t.circle(40, 180)
            t.goto(x + 40, y)
            t.circle(40, 180)
            t.end_fill()
            
            t.penup()
            t.goto(x, 150 - 80)
            t.color(energy["color"])
            t.write(energy["name"], align="center", font=("Comic Sans MS", 18, "bold"))
            
            t.goto(x, 150 - 110)
            t.color("#333333")
            t.write(energy["desc"], align="center", font=("Comic Sans MS", 14, "normal"))
            
        elif energy["type"] == "bio":
            x, y = 280, 150
            t.color("#FF8C00")
            t.goto(x, y)
            t.begin_fill()
            t.pendown()
            t.setheading(90)
            for _ in range(2):
                t.forward(60)
                t.right(60)
                t.forward(60)
                t.right(120)
            t.end_fill()
            
            t.penup()
            t.goto(300, y - 80)
            t.color(energy["color"])
            t.write(energy["name"], align="center", font=("Comic Sans MS", 18, "bold"))
            
            t.goto(300, y - 110)
            t.color("#333333")
            t.write(energy["desc"], align="center", font=("Comic Sans MS", 14, "normal"))
        
        screen.update()
    
    intro_y = -80
    for line in new_energy_intro:
        draw_text(line, intro_y, "#333333", 16)
        intro_y -= 25
    
    draw_button(0, -240, 150, 40, "返回主菜单", "#FF6347", show_main_menu)
    
    draw_text("按B键返回主菜单", -300, "#666666", 16)
    
    screen.onkey(show_main_menu, "b")
    screen.listen()

questions = [
    {"q": "太阳能属于新能源吗？", "a": "是", "options": ["是", "否"]},
    {"q": "风能会产生污染吗？", "a": "不会", "options": ["会", "不会"]},
    {"q": "太阳能板在白天能发电吗？", "a": "能", "options": ["能", "不能"]},
    {"q": "新能源能减少温室气体排放吗？", "a": "能", "options": ["能", "不能"]}
]

current_question_index = 0
correct_count = 0

def show_question():
    global current_question_index, current_energy_turtle, label_turtle, new_box_turtle, old_box_turtle, current_game_item
    
    clear_stars()
    clear_menu_buttons()
    
    if current_energy_turtle:
        current_energy_turtle.hideturtle()
        current_energy_turtle.clear()
        current_energy_turtle = None
    
    if label_turtle:
        label_turtle.clear()
        label_turtle = None
    
    if new_box_turtle:
        new_box_turtle.clear()
        new_box_turtle = None
    
    if old_box_turtle:
        old_box_turtle.clear()
        old_box_turtle = None
    
    current_game_item = 0
    
    pen.clear()
    draw_title("新能源知识竞答")
    
    if current_question_index < len(questions):
        q = questions[current_question_index]
        
        for y in range(150, 130, -2):
            pen.clear()
            draw_title("新能源知识竞答")
            draw_text(f"问题 {current_question_index + 1}/{len(questions)}", 220, "#FF1493", 22)
            draw_text(q["q"], y, "#333333", 24)
            screen.update()
            time.sleep(0.01)
        
        draw_text(f"1. {q['options'][0]}", 70, "#32CD32", 22)
        screen.update()
        time.sleep(0.2)
        
        draw_text(f"2. {q['options'][1]}", 20, "#FF6347", 22)
        screen.update()
        time.sleep(0.2)
        
        draw_button(-100, -50, 180, 40, q["options"][0], "#32CD32", lambda: check_answer(q["options"][0]))
        draw_button(100, -50, 180, 40, q["options"][1], "#FF6347", lambda: check_answer(q["options"][1]))
        
        draw_text("按1或2选择答案，按B键返回主菜单", -170, "#666666", 16)
        
        screen.onkey(lambda: check_answer(q["options"][0]), "1")
        screen.onkey(lambda: check_answer(q["options"][1]), "2")
        screen.onkey(show_main_menu, "b")
        screen.listen()
    else:
        show_quiz_result()

def check_answer(answer):
    global current_question_index, correct_count
    q = questions[current_question_index]
    if answer == q["a"]:
        correct_count += 1
        show_correct_effect()
        draw_text("回答正确！", -20, "#32CD32", 28)
    else:
        show_wrong_effect()
        draw_text(f"回答错误！正确答案是: {q['a']}", -20, "#FF6347", 28)
    
    screen.update()
    time.sleep(1)
    current_question_index += 1
    show_question()

def show_quiz_result():
    pen.clear()
    draw_title("竞答结果")
    draw_text(f"你答对了 {correct_count}/{len(questions)} 题", 100, "#FF1493", 28)
    draw_text("按B键返回主菜单", 20, "#666666", 18)
    screen.onkey(show_main_menu, "b")
    screen.listen()

game_items = [
    {"name": "太阳能", "type": "new", "color": "#FFD700", "draw_type": "solar"},
    {"name": "风能", "type": "new", "color": "#32CD32", "draw_type": "wind"},
    {"name": "水能", "type": "new", "color": "#1E90FF", "draw_type": "water"},
    {"name": "生物质能", "type": "new", "color": "#FF8C00", "draw_type": "bio"},
    {"name": "煤炭", "type": "old", "color": "#2F4F4F", "draw_type": "coal"},
    {"name": "石油", "type": "old", "color": "#8B4513", "draw_type": "oil"},
    {"name": "天然气", "type": "old", "color": "#708090", "draw_type": "gas"},
    {"name": "核能", "type": "old", "color": "#9370DB", "draw_type": "nuclear"}
]

current_game_item = 0
game_score = 0
current_energy_turtle = None
new_box_turtle = None
old_box_turtle = None
label_turtle = None
stars = []
clouds = []
intro_turtles = []

def draw_box(t, x, y, color, label):
    t.clear()
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(180)
        t.right(90)
        t.forward(140)
        t.right(90)
    t.end_fill()
    t.penup()
    t.goto(x + 90, y - 70)
    t.color("white")
    t.write(label, align="center", font=("Comic Sans MS", 20, "bold"))
    screen.update()

def create_decorations():
    for _ in range(8):
        x = random.randint(-450, 450)
        y = random.randint(200, 350)
        size = random.randint(15, 25)
        color = random.choice(["#FFD700", "#FF69B4", "#00CED1", "#FF6347"])
        stars.append(draw_star(x, y, size, color))

def clear_stars():
    for star in stars:
        star.clear()
    stars.clear()

def show_sorting_game():
    global current_game_item, game_score, current_energy_turtle, new_box_turtle, old_box_turtle, label_turtle, stars, clouds
    
    clear_menu_buttons()
    
    if current_game_item == 0:
        game_score = 0
        clear_stars()
        create_decorations()
    
    if new_box_turtle:
        new_box_turtle.clear()
        new_box_turtle = None
    
    if old_box_turtle:
        old_box_turtle.clear()
        old_box_turtle = None
    
    pen.clear()
    draw_title("能源分类游戏")
    draw_text(f"得分: {game_score}/{len(game_items)}", 240, "#FF1493", 24)
    draw_text("拖动能源到正确的箱子", 180, "#333333", 20)
    
    new_box_turtle = turtle.Turtle()
    new_box_turtle.speed(0)
    new_box_turtle.hideturtle()
    draw_box(new_box_turtle, -350, -220, "#32CD32", "新能源")
    
    old_box_turtle = turtle.Turtle()
    old_box_turtle.speed(0)
    old_box_turtle.hideturtle()
    draw_box(old_box_turtle, 170, -220, "#FF6347", "常规能源")
    
    if current_game_item < len(game_items):
        item = game_items[current_game_item]
        
        current_energy_turtle = turtle.Turtle()
        current_energy_turtle.speed(0)
        current_energy_turtle.penup()
        current_energy_turtle.goto(0, 50)
        current_energy_turtle.hideturtle()
        current_energy_turtle.shape("circle")  # 设置一个可点击的形状
        current_energy_turtle.shapesize(5)  # 设置大小以便点击
        current_energy_turtle.color("white")
        current_energy_turtle.showturtle()
        
        screen.update()
        
        label_turtle = turtle.Turtle()
        label_turtle.speed(0)
        label_turtle.hideturtle()
        label_turtle.penup()
        label_turtle.goto(0, 50)
        label_turtle.color(item["color"])
        label_turtle.write(item["name"], align="center", font=("Comic Sans MS", 55, "bold"))
        screen.update()
        
        # 绑定拖拽事件到current_energy_turtle
        current_energy_turtle.ondrag(drag_drag)
        current_energy_turtle.onrelease(drag_end)
        
        screen.onkey(show_main_menu, "b")
        screen.listen()
    else:
        show_sorting_result()

def drag_drag(x, y):
    current_energy_turtle.goto(x, y)
    label_turtle.clear()
    label_turtle.goto(x, y)
    item = game_items[current_game_item]
    label_turtle.color(item["color"])
    label_turtle.write(item["name"], align="center", font=("Comic Sans MS", 55, "bold"))
    screen.update()

def drag_end(x, y):
    global current_game_item, game_score
    current_energy_turtle.ondrag(None)
    current_energy_turtle.onrelease(None)
    
    item = game_items[current_game_item]
    pos = label_turtle.pos()
    
    in_new_box = -350 < pos[0] < -170 and -360 < pos[1] < -220
    in_old_box = 170 < pos[0] < 350 and -360 < pos[1] < -220
    
    if in_new_box and item["type"] == "new":
        game_score += 1
        show_correct_effect()
        draw_text("分类正确！", 80, "#32CD32", 32)
    elif in_old_box and item["type"] == "old":
        game_score += 1
        show_correct_effect()
        draw_text("分类正确！", 80, "#32CD32", 32)
    else:
        show_wrong_effect()
        draw_text("分类错误！", 80, "#FF6347", 32)
        # 将能源文字移回原位置
        label_turtle.clear()
        label_turtle.goto(0, 50)
        label_turtle.color(item["color"])
        label_turtle.write(item["name"], align="center", font=("Comic Sans MS", 55, "bold"))
        screen.update()
        time.sleep(1)
        show_sorting_game()  # 重新显示当前项而不是直接进入下一项
        return
    
    screen.update()
    time.sleep(1)
    current_game_item += 1
    show_sorting_game()

def show_correct_effect():
    effect = turtle.Turtle()
    effect.speed(0)
    effect.hideturtle()
    effect.penup()
    effect.goto(0, 0)
    effect.color("#FFD700")
    
    for i in range(8):
        effect.penup()
        effect.goto(0, 0)
        effect.setheading(i * 45)
        effect.pendown()
        effect.forward(50)
        effect.backward(50)
        screen.update()
        time.sleep(0.05)
    
    effect.clear()
    effect.hideturtle()

def show_wrong_effect():
    effect = turtle.Turtle()
    effect.speed(0)
    effect.hideturtle()
    effect.penup()
    effect.goto(-30, 0)
    effect.color("#FF0000")
    effect.width(5)
    
    effect.pendown()
    effect.goto(30, 60)
    effect.penup()
    effect.goto(30, 0)
    effect.pendown()
    effect.goto(-30, 60)
    
    screen.update()
    time.sleep(0.3)
    
    effect.clear()
    effect.hideturtle()

def show_sorting_result():
    global new_box_turtle, old_box_turtle
    
    clear_stars()
    clear_menu_buttons()
    
    if new_box_turtle:
        new_box_turtle.clear()
        new_box_turtle = None
    
    if old_box_turtle:
        old_box_turtle.clear()
        old_box_turtle = None
    
    pen.clear()
    draw_title("分类游戏结果")
    draw_text(f"你得分: {game_score}/{len(game_items)}", 100, "#FF1493", 28)
    
    draw_button(0, -50, 150, 40, "返回主菜单", "#32CD32", show_main_menu)
    
    draw_text("按B键返回主菜单", 20, "#666666", 18)
    screen.onkey(show_main_menu, "b")
    screen.listen()

def show_main_menu():
    global current_energy_turtle, label_turtle, new_box_turtle, old_box_turtle, current_game_item, intro_turtles
    
    clear_stars()
    clear_menu_buttons()
    
    for t in intro_turtles:
        t.clear()
        t.hideturtle()
    intro_turtles.clear()
    
    if current_energy_turtle:
        current_energy_turtle.hideturtle()
        current_energy_turtle.clear()
        current_energy_turtle = None
    
    if label_turtle:
        label_turtle.clear()
        label_turtle = None
    
    if new_box_turtle:
        new_box_turtle.clear()
        new_box_turtle = None
    
    if old_box_turtle:
        old_box_turtle.clear()
        old_box_turtle = None
    
    current_game_item = 0
    
    pen.clear()
    draw_title("未来的能源")
    draw_text("请选择一个功能:", 180, "#333333", 22)
    
    draw_button(0, 120, 250, 50, "新能源介绍", "#FFD700", show_energy_intro)
    draw_button(0, 50, 250, 50, "知识竞答", "#32CD32", show_question)
    draw_button(0, -20, 250, 50, "能源分类游戏", "#1E90FF", show_sorting_game)
    
    draw_text("按数字键1-3或点击按钮选择功能", -100, "#666666", 18)
    
    screen.onkey(show_energy_intro, "1")
    screen.onkey(show_question, "2")
    screen.onkey(show_sorting_game, "3")
    screen.listen()

class EnergyCard(turtle.Turtle):
    def __init__(self, name, energy_type, color, draw_type):
        super().__init__()
        self.speed(0)
        self.hideturtle()
        self.penup()
        self.name = name
        self.energy_type = energy_type
        self.color(color)
        self.draw_type = draw_type
        self.original_position = (0, 0)
        self.reset_position()
        self.draw_card()
        self.ondrag(self.on_drag)
        self.onclick(self.on_click)
    
    def draw_card(self):
        """绘制能源卡片"""
        self.clear()
        self.penup()
        self.goto(self.original_position)
        self.begin_fill()
        self.circle(50)
        self.end_fill()
        self.penup()
        self.goto(self.original_position[0], self.original_position[1] - 40)
        self.color("white")
        self.write(self.name, align="center", font=("Arial", 12, "bold"))
        self.showturtle()
    
    def reset_position(self):
        """重置卡片位置"""
        self.goto(self.original_position)
    
    def on_drag(self, x, y):
        """处理拖拽事件"""
        self.goto(x, y)
    
    def on_click(self, x, y):
        """处理点击事件"""
        global current_dragging_card
        current_dragging_card = self
        screen.onscreenclick(self.on_release, 1)  # 绑定释放事件
    
    def on_release(self, x, y):
        """处理释放事件"""
        global current_dragging_card
        if current_dragging_card is None:
            return
            
        card = current_dragging_card
        cx, cy = card.pos()
        drop_type = check_drop_location(cx, cy)
        
        # 清除之前的反馈文本
        pen.clear()
        
        if drop_type:
            # 如果能源类型匹配
            if card.energy_type == drop_type:
                # 显示正确反馈
                pen.penup()
                pen.goto(cx, cy - 40)
                pen.color("green")
                pen.write("正确！", align="center", font=("Arial", 12, "bold"))
            else:
                # 显示错误反馈并重置位置
                pen.penup()
                pen.goto(cx, cy - 40)
                pen.color("red")
                pen.write("错误！", align="center", font=("Arial", 12, "bold"))
                card.reset_position()
        else:
            # 如果不在框内，重置位置
            card.reset_position()
        
        # 重置拖拽状态
        current_dragging_card = None
        card.ondrag(None)
        screen.onscreenclick(None, 1)  # 移除释放事件绑定

def check_drop_location(x, y):
    """检查能源是否在正确的框内"""
    if -350 < x < -170 and -360 < y < -220:
        return "new"
    elif 170 < x < 350 and -360 < y < -220:
        return "old"
    return None

current_dragging_card = None

create_clouds()
show_main_menu()
screen.update()
turtle.done()