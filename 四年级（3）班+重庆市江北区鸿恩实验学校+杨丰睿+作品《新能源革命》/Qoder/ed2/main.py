# 新能源革命 - 海龟编辑器项目
# 作者：杨丰睿
# 作品主题：未来的能源

import turtle
import random
import time

# 设置屏幕
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("lightblue")
screen.title("新能源革命")

# 创建画笔
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# 创建汽车
car = turtle.Turtle()
car.shape("square")
car.color("blue")
car.penup()
car.goto(-200, -50)
car.shapesize(2, 4)

# 全局变量
current_section = 0  # 0-主菜单, 1-介绍, 2-知识竞答, 3-分类游戏, 4-太阳能行驶
energy_types = ["太阳能", "风能", "水能", "地热能", "生物质能"]
energy_descriptions = [
    "太阳能是来自太阳的清洁能源，通过太阳能板转化为电能，无污染且可再生。",
    "风能是利用风力驱动风车发电，是一种清洁且可持续的能源。",
    "水能是利用水流的动能发电，是一种成熟的清洁能源技术。",
    "地热能是利用地球内部的热量，是一种稳定的清洁能源。",
    "生物质能是利用植物和有机物产生的能源，可循环利用。"
]
questions = [
    {"question": "太阳能是来自哪里的能源？", "options": ["A. 地球", "B. 太阳", "C. 风", "D. 水"], "answer": "B"},
    {"question": "风能是通过什么方式发电的？", "options": ["A. 太阳能板", "B. 风车", "C. 水流", "D. 燃烧"], "answer": "B"},
    {"question": "哪种能源是利用水流的动能？", "options": ["A. 太阳能", "B. 风能", "C. 水能", "D. 地热能"], "answer": "C"},
    {"question": "地热能来自哪里？", "options": ["A. 太阳", "B. 风", "C. 地球内部", "D. 生物质"], "answer": "C"},
    {"question": "生物质能主要来源于什么？", "options": ["A. 矿物", "B. 化石燃料", "C. 植物和有机物", "D. 核反应"], "answer": "C"}
]
correct_answers = 0
total_questions = 0
score = 0
sun_energy = 0  # 太阳能收集量
game_active = False  # 游戏是否活跃

# 能源角色类
class EnergySprite(turtle.Turtle):
    def __init__(self, energy_type, shape_id):
        super().__init__()
        self.energy_type = energy_type
        self.shape_id = shape_id
        self.penup()
        self.hideturtle()
        self.speed(0)
        
        # 根据能源类型设置不同的外观
        if energy_type == "太阳能":
            self.color("yellow")
            self.shape("circle")
            self.shapesize(2)
        elif energy_type == "风能":
            self.color("lightblue")
            self.shape("arrow")
            self.shapesize(2, 3)
        elif energy_type == "水能":
            self.color("blue")
            self.shape("circle")
            self.shapesize(2)
        elif energy_type == "地热能":
            self.color("red")
            self.shape("circle")
            self.shapesize(2)
        elif energy_type == "生物质能":
            self.color("green")
            self.shape("circle")
            self.shapesize(2)
    
    def show_if_correct_id(self, intro_id):
        """根据能源介绍编号判断是否出现"""
        if self.shape_id == intro_id:
            self.showturtle()
            return True
        else:
            self.hideturtle()
            return False

# 分类游戏能源卡片类
class EnergyCard(turtle.Turtle):
    def __init__(self, name, energy_type, x, y):
        super().__init__()
        self.name = name
        self.energy_type = energy_type  # "新能源" 或 "常规能源"
        self.start_x = x
        self.start_y = y
        self.hideturtle()  # 隐藏海龟图标
        self.penup()
        self.goto(x, y)
        
        # 显示能源名称
        self.draw_label()
        
    def draw_label(self):
        """绘制标签"""
        # 保存当前位置和状态
        x, y = self.pos()
        heading = self.heading()
        
        # 绘制文本
        pen.penup()
        pen.goto(x, y-10)
        pen.color("black")
        pen.write(self.name, align="center", font=("Arial", 12, "normal"))
        
        # 恢复原来的状态
        self.setheading(heading)
        self.goto(x, y)
    
    def reset_position(self):
        """重置到初始位置"""
        self.goto(self.start_x, self.start_y)
        self.draw_label()

def clear_screen():
    """清空屏幕"""
    pen.clear()

def draw_button(x, y, width, height, text, color="lightgreen"):
    """绘制按钮"""
    pen.penup()
    pen.goto(x + width/2, y - height/2 + 10)
    pen.color("black")
    pen.write(text, align="center", font=("Arial", 16, "normal"))

def show_main_menu():
    """显示主菜单"""
    global current_section
    current_section = 0
    clear_screen()
    
    # 标题
    pen.penup()
    pen.goto(0, 200)
    pen.color("darkgreen")
    pen.write("新能源革命", align="center", font=("Arial", 30, "bold"))
    
    # 介绍
    pen.goto(0, 100)
    pen.color("black")
    pen.write("发展新能源对环境保护和可持续发展具有重要意义", align="center", font=("Arial", 16, "normal"))
    pen.goto(0, 70)
    pen.write("本程序包含三个部分：能源介绍、知识竞答、分类游戏", align="center", font=("Arial", 16, "normal"))
    
    # 按钮
    draw_button(-100, 0, 200, 50, "能源介绍")
    draw_button(-100, -70, 200, 50, "知识竞答")
    draw_button(-100, -140, 200, 50, "分类游戏")
    draw_button(-100, -210, 200, 50, "太阳能行驶")

def show_energy_intro():
    """显示能源介绍"""
    global current_section
    current_section = 1
    clear_screen()
    
    pen.penup()
    pen.goto(0, 250)
    pen.color("darkgreen")
    pen.write("新能源介绍", align="center", font=("Arial", 24, "bold"))
    
    # 绘制能源图标
    y_positions = [150, 50, -50, -150, -250]
    for i, energy in enumerate(energy_types):
        pen.goto(-300, y_positions[i])
        pen.color("orange")
        pen.write(f"{i+1}. {energy}", align="left", font=("Arial", 18, "bold"))
        
        pen.goto(-300, y_positions[i]-30)
        pen.color("black")
        pen.write(energy_descriptions[i], align="left", font=("Arial", 12, "normal"))
    
    # 创建能源角色并根据编号显示
    energy_sprites = []
    for i, energy in enumerate(energy_types):
        sprite = EnergySprite(energy, i+1)  # 每个能源对应一个编号
        sprite.goto(200, y_positions[i])
        sprite.show_if_correct_id(i+1)  # 根据编号显示对应的能源角色
        energy_sprites.append(sprite)
    
    # 返回按钮
    draw_button(250, -250, 150, 40, "返回主菜单")

def ask_question():
    """提出问题"""
    global current_section, total_questions, correct_answers
    if total_questions >= len(questions):
        show_game_result()
        return
    
    clear_screen()
    current_section = 2
    
    question_data = questions[total_questions]
    
    pen.penup()
    pen.goto(0, 200)
    pen.color("darkgreen")
    pen.write(f"问题 {total_questions+1}/{len(questions)}", align="center", font=("Arial", 20, "bold"))
    
    pen.goto(0, 100)
    pen.color("black")
    pen.write(question_data["question"], align="center", font=("Arial", 16, "normal"))
    
    y_pos = 30
    for option in question_data["options"]:
        pen.goto(0, y_pos)
        pen.write(option, align="center", font=("Arial", 14, "normal"))
        y_pos -= 40
    
    pen.goto(0, -150)
    pen.color("blue")
    pen.write("点击A、B、C或D来回答", align="center", font=("Arial", 14, "normal"))

def show_game_result():
    """显示游戏结果"""
    global current_section
    current_section = 5
    clear_screen()
    
    pen.penup()
    pen.goto(0, 100)
    pen.color("darkgreen")
    pen.write("知识竞答完成！", align="center", font=("Arial", 24, "bold"))
    
    result_text = f"你答对了 {correct_answers} 题，共 {total_questions} 题"
    pen.goto(0, 30)
    pen.color("black")
    pen.write(result_text, align="center", font=("Arial", 18, "normal"))
    
    percentage = (correct_answers / total_questions) * 100 if total_questions > 0 else 0
    pen.goto(0, -20)
    pen.write(f"正确率: {percentage:.1f}%", align="center", font=("Arial", 16, "normal"))
    
    draw_button(-100, -100, 200, 50, "返回主菜单")

def show_classification_game():
    """显示分类游戏"""
    global current_section, energy_cards
    current_section = 3
    clear_screen()
    
    pen.penup()
    pen.goto(0, 250)
    pen.color("darkgreen")
    pen.write("新能源分类游戏", align="center", font=("Arial", 24, "bold"))
    
    pen.goto(0, 200)
    pen.color("black")
    pen.write("将新能源拖到绿色框中，常规能源拖到红色框中", align="center", font=("Arial", 16, "normal"))
    
    # 绘制分类框
    pen.penup()
    pen.goto(-200, -90)
    pen.color("black")
    pen.write("新能源", align="center", font=("Arial", 16, "bold"))
    
    pen.goto(200, -99)
    pen.color("black")
    pen.write("常规能源", align="center", font=("Arial", 16, "bold"))
    
    # 创建能源卡片
    energies = [
        {"name": "太阳能", "type": "新能源", "x": -350, "y": 100},
        {"name": "风能", "type": "新能源", "x": -250, "y": 100},
        {"name": "石油", "type": "常规能源", "x": -150, "y": 100},
        {"name": "煤炭", "type": "常规能源", "x": -50, "y": 100},
        {"name": "水能", "type": "新能源", "x": 50, "y": 100},
        {"name": "天然气", "type": "常规能源", "x": 150, "y": 100}
    ]
    
    # 存储所有能源卡片
    energy_cards = []
    for energy in energies:
        card = EnergyCard(energy["name"], energy["type"], energy["x"], energy["y"])
        energy_cards.append(card)
    
    draw_button(250, -250, 150, 40, "返回主菜单")

def check_drop_location(x, y):
    """检查拖放位置是否正确"""
    global score
    
    # 检查是否在新能源框内
    if -300 <= x <= -100 and -150 <= y <= -50:
        return "新能源"
    # 检查是否在常规能源框内
    elif 100 <= x <= 300 and -150 <= y <= -50:
        return "常规能源"
    else:
        return None

def on_card_click(x, y):
    """处理卡片点击事件"""
    global current_section
    
    if current_section != 3:  # 只在分类游戏时处理
        return
    
    # 检查是否有卡片被点击
    for card in energy_cards:
        cx, cy = card.pos()
        # 简单的距离判断，检查点击是否在卡片范围内
        if abs(x - cx) < 40 and abs(y - cy) < 20:
            card.ondrag(drag_card)  # 设置拖拽事件
            break

def drag_card(x, y):
    """拖拽卡片"""
    for card in energy_cards:
        if card.isvisible():  # 只处理可见的卡片
            card.ondrag(None)  # 禁用当前拖拽事件
            card.goto(x, y)
            card.ondrag(drag_card)  # 重新设置拖拽事件
            break

def on_card_release(x, y):
    """处理卡片释放事件"""
    global current_section, score
    
    if current_section != 3:  # 只在分类游戏时处理
        return
    
    # 检查所有卡片是否在正确位置
    for card in energy_cards:
        cx, cy = card.pos()
        drop_type = check_drop_location(cx, cy)
        
        if drop_type:
            # 如果能源类型匹配
            if card.energy_type == drop_type:
                # 显示正确反馈
                pen.penup()
                pen.goto(cx, cy - 40)
                pen.color("green")
                pen.write("正确！", align="center", font=("Arial", 12, "bold"))
                score += 10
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

def show_solar_car_game():
    """显示太阳能行驶游戏"""
    global current_section, sun_energy, game_active
    current_section = 4
    game_active = True
    sun_energy = 0
    clear_screen()
    
    pen.penup()
    pen.goto(0, 250)
    pen.color("darkgreen")
    pen.write("太阳能行驶游戏", align="center", font=("Arial", 24, "bold"))
    
    pen.goto(0, 200)
    pen.color("black")
    pen.write("使用方向键控制太阳能汽车，收集阳光获得能量", align="center", font=("Arial", 16, "normal"))
    
    # 绘制道路
    pen.goto(-400, 0)
    pen.pendown()
    pen.color("gray")
    pen.pensize(5)
    pen.goto(400, 0)
    pen.penup()
    
    # 绘制汽车
    car.goto(-300, -50)
    car.showturtle()
    
    # 创建太阳
    create_sun()
    
    # 显示能量值
    update_energy_display()
    
    # 返回按钮
    draw_button(250, -250, 150, 40, "返回主菜单")
    
    # 开始游戏循环
    screen.ontimer(game_loop, 100)

def create_sun():
    """创建太阳图标"""
    global sun
    sun = turtle.Turtle()
    sun.shape("circle")
    sun.color("yellow")
    sun.penup()
    sun.goto(250, 150)
    sun.shapesize(3)

def update_energy_display():
    """更新能量显示"""
    pen.penup()
    pen.goto(-275, 230)
    pen.color("orange")
    pen.write(f"太阳能: {sun_energy}", align="center", font=("Arial", 14, "bold"))

def game_loop():
    """游戏主循环"""
    global game_active, sun_energy
    
    if current_section != 4 or not game_active:
        return
    
    # 检查汽车是否接近太阳
    car_x, car_y = car.pos()
    sun_x, sun_y = sun.pos()
    
    distance = ((car_x - sun_x) ** 2 + (car_y - sun_y) ** 2) ** 0.5
    
    if distance < 50:  # 如果汽车接近太阳
        sun_energy += 1
        # 移动太阳到新位置
        new_x = random.randint(-300, 300)
        new_y = random.randint(100, 200)
        sun.goto(new_x, new_y)
        update_energy_display()
    
    # 继续游戏循环
    screen.ontimer(game_loop, 100)

def move_car_forward():
    """向前移动汽车"""
    global current_section
    if current_section == 4:
        car.forward(20)
        # 如果汽车超出屏幕右侧，重置到左侧
        if car.xcor() > 400:
            car.goto(-300, car.ycor())

def move_car_backward():
    """向后移动汽车"""
    global current_section
    if current_section == 4:
        car.backward(20)
        # 如果汽车超出屏幕左侧，重置到右侧
        if car.xcor() < -400:
            car.goto(300, car.ycor())

def turn_car_left():
    """向左转汽车"""
    global current_section
    if current_section == 4:
        car.left(15)

def turn_car_right():
    """向右转汽车"""
    global current_section
    if current_section == 4:
        car.right(15)

def handle_click(x, y):
    """处理鼠标点击事件"""
    global current_section, game_active
    
    if current_section == 0:  # 主菜单
        if -100 <= x <= 100 and 0 <= y <= 50:  # 能源介绍
            show_energy_intro()
        elif -100 <= x <= 100 and -70 <= y <= -20:  # 知识竞答
            total_questions = 0
            correct_answers = 0
            ask_question()
        elif -100 <= x <= 100 and -140 <= y <= -90:  # 分类游戏
            show_classification_game()
        elif -100 <= x <= 100 and -210 <= y <= -160:  # 太阳能行驶
            show_solar_car_game()
    elif current_section == 1 or current_section == 3 or current_section == 4 or current_section == 5:  # 各个功能页面的返回按钮
        if 250 <= x <= 400 and -250 <= y <= -210:  # 返回主菜单按钮
            show_main_menu()
            game_active = False  # 停止游戏循环
            car.hideturtle()  # 隐藏汽车
            if 'sun' in globals():
                sun.hideturtle()  # 隐藏太阳
    elif current_section == 3:  # 分类游戏中的点击
        on_card_click(x, y)

def handle_key_press(key):
    """处理键盘按键事件"""
    global total_questions, correct_answers
    
    if current_section == 2:  # 知识竞答
        if key in ['a', 'b', 'c', 'd', 'A', 'B', 'C', 'D']:
            user_answer = key.upper()
            correct_answer = questions[total_questions]["answer"]
            
            if user_answer == correct_answer:
                correct_answers += 1
            
            total_questions += 1
            ask_question()
    elif current_section == 4:  # 太阳能行驶游戏
        if key == 'Up':
            move_car_forward()
        elif key == 'Down':
            move_car_backward()
        elif key == 'Left':
            turn_car_left()
        elif key == 'Right':
            turn_car_right()

# 绑定事件
screen.onclick(handle_click)
screen.onkeypress(lambda: handle_key_press('a'), 'a')
screen.onkeypress(lambda: handle_key_press('b'), 'b')
screen.onkeypress(lambda: handle_key_press('c'), 'c')
screen.onkeypress(lambda: handle_key_press('d'), 'd')
screen.onkeypress(lambda: handle_key_press('A'), 'A')
screen.onkeypress(lambda: handle_key_press('B'), 'B')
screen.onkeypress(lambda: handle_key_press('C'), 'C')
screen.onkeypress(lambda: handle_key_press('D'), 'D')
screen.onkeypress(lambda: handle_key_press('Up'), 'Up')
screen.onkeypress(lambda: handle_key_press('Down'), 'Down')
screen.onkeypress(lambda: handle_key_press('Left'), 'Left')
screen.onkeypress(lambda: handle_key_press('Right'), 'Right')
screen.listen()

# 隐藏不必要的海龟
car.hideturtle()

# 显示主菜单
show_main_menu()

# 保持窗口打开
turtle.done()