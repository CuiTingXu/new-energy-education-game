# -*- coding: utf-8 -*-
"""
作品名称：新能源革命
作者：杨丰睿
班级：四年级（3）班 重庆市江北区鸿恩实验学校
创作说明：通过三个部分介绍新能源，包括新能源介绍、知识竞答和分类游戏
"""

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
pen.hideturtle()
pen.speed(0)
pen.penup()

# 全局变量
energy_introduce_num = 1  # 能源介绍编号
correct_count = 0  # 正确答题数
medal_count = 0  # 奖牌数
game_mode = 1  # 游戏模式：1-介绍，2-问答，3-分类游戏，4-太阳能行驶

# 角色类定义
class EnergySprite(turtle.Turtle):
    def __init__(self, shape_name, energy_num):
        super().__init__()
        self.energy_num = energy_num
        self.shape(shape_name)
        self.penup()
        self.speed(0)
        
    def check_appear(self, introduce_num):
        """根据能源介绍编号判断是否出现"""
        if self.energy_num == introduce_num:
            self.showturtle()
            return True
        else:
            self.hideturtle()
            return False

# 创建能源角色
solar_energy = EnergySprite("circle", 1)  # 太阳能
solar_energy.color("yellow")
solar_energy.goto(-200, 100)
solar_energy.hideturtle()

wind_energy = EnergySprite("triangle", 2)  # 风能
wind_energy.color("lightgreen")
wind_energy.goto(-100, 100)
wind_energy.hideturtle()

water_energy = EnergySprite("square", 3)  # 水能
water_energy.color("blue")
water_energy.goto(0, 100)
water_energy.hideturtle()

geothermal_energy = EnergySprite("circle", 4)  # 地热能
geothermal_energy.color("orange")
geothermal_energy.goto(100, 100)
geothermal_energy.hideturtle()

biomass_energy = EnergySprite("square", 5)  # 生物质能
biomass_energy.color("brown")
biomass_energy.goto(200, 100)
biomass_energy.hideturtle()

# 箱子角色
class Box(turtle.Turtle):
    def __init__(self, x, y, box_type):
        super().__init__()
        self.box_type = box_type  # 1-新能源箱，2-常规能源箱
        self.shape("square")
        self.shapesize(3, 4)
        if box_type == 1:
            self.color("green")
        else:
            self.color("red")
        self.penup()
        self.goto(x, y)

# 创建箱子
renewable_box = Box(-150, -150, 1)  # 新能源箱
fossil_box = Box(150, -150, 2)      # 常规能源箱

# 奖牌角色
class Medal(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("gold")
        self.shapesize(1.5)
        self.penup()
        self.hideturtle()

# 奖牌列表
medals = []
for i in range(5):
    medal = Medal()
    medal.goto(-300 + i * 100, 200)
    medals.append(medal)

# 汽车角色
class Car(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("blue")
        self.penup()
        self.goto(0, -200)
        self.setheading(90)
        self.speed(1)
        self.energy_level = 100  # 能量等级

car = Car()

# 太阳角色（太阳能来源）
class Sun(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("yellow")
        self.penup()
        self.goto(0, 250)
        self.shapesize(2)

sun = Sun()

# 显示文本函数
def show_text(text, x, y, size=16, color="black"):
    pen.goto(x, y)
    pen.color(color)
    pen.write(text, align="center", font=("Arial", size, "normal"))

# 清除屏幕
def clear_screen():
    pen.clear()

# 新能源介绍部分
def energy_introduction():
    global energy_introduce_num
    
    clear_screen()
    show_text("新能源介绍", 0, 250, 24, "darkblue")
    
    # 根据编号显示对应的能源
    if energy_introduce_num == 1:
        solar_energy.check_appear(energy_introduce_num)
        show_text("太阳能 - 清洁可再生的能源", 0, 50, 18, "orange")
        show_text("太阳能是来自太阳的能量，", 0, 20, 14)
        show_text("通过太阳能板转换为电能，", 0, 0, 14)
        show_text("是一种清洁、可再生的能源。", 0, -20, 14)
    elif energy_introduce_num == 2:
        wind_energy.check_appear(energy_introduce_num)
        show_text("风能 - 利用风力发电", 0, 50, 18, "green")
        show_text("风能是利用风力驱动风车", 0, 20, 14)
        show_text("带动发电机产生电能，", 0, 0, 14)
        show_text("是一种环保的可再生能源。", 0, -20, 14)
    elif energy_introduce_num == 3:
        water_energy.check_appear(energy_introduce_num)
        show_text("水能 - 利用水流发电", 0, 50, 18, "blue")
        show_text("水能利用水流的动能", 0, 20, 14)
        show_text("推动水轮机发电，", 0, 0, 14)
        show_text("是一种稳定可靠的可再生能源。", 0, -20, 14)
    elif energy_introduce_num == 4:
        geothermal_energy.check_appear(energy_introduce_num)
        show_text("地热能 - 地球内部的热能", 0, 50, 18, "orange")
        show_text("地热能是来自地球内部的热能，", 0, 20, 14)
        show_text("可用于供暖和发电，", 0, 0, 14)
        show_text("是一种稳定的可再生能源。", 0, -20, 14)
    elif energy_introduce_num == 5:
        biomass_energy.check_appear(energy_introduce_num)
        show_text("生物质能 - 有机物转化的能源", 0, 50, 18, "brown")
        show_text("生物质能是通过生物质", 0, 20, 14)
        show_text("如植物、动物废料等转化的能源，", 0, 0, 14)
        show_text("是一种可再生的清洁能源。", 0, -20, 14)
    
    # 显示导航信息
    show_text("按空格键继续下一个能源介绍", 0, -230, 14, "gray")
    show_text("按M键返回主菜单", 0, -250, 14, "gray")

# 知识竞答部分
questions = [
    {"question": "太阳能是可再生能源吗？", "options": ["A. 是", "B. 否"], "answer": "A", "explanation": "太阳能是来自太阳的能量，可以持续利用，是可再生能源。"},
    {"question": "风能发电需要什么？", "options": ["A. 风力", "B. 水流"], "answer": "A", "explanation": "风能发电利用风力驱动风车带动发电机发电。"},
    {"question": "以下哪个是新能源？", "options": ["A. 煤炭", "B. 太阳能"], "answer": "B", "explanation": "太阳能是新能源，煤炭是传统化石能源。"},
    {"question": "新能源对环境有什么好处？", "options": ["A. 污染大", "B. 清洁环保"], "answer": "B", "explanation": "新能源如太阳能、风能等，使用过程中不产生污染，非常环保。"},
    {"question": "水能属于哪种能源？", "options": ["A. 可再生能源", "B. 不可再生能源"], "answer": "A", "explanation": "水能利用水流的动能发电，只要有水循环，就能持续产生能量。"}
]

current_question = 0

# 用于跟踪已回答的问题
answered_questions = set()

def knowledge_quiz():
    global current_question
    
    clear_screen()
    show_text("新能源知识竞答", 0, 250, 24, "darkblue")
    show_text(f"题目 {current_question + 1}/{len(questions)}", 0, 220, 16, "gray")
    
    if current_question < len(questions):
        q = questions[current_question]
        show_text(q["question"], 0, 100, 16)
        
        for i, option in enumerate(q["options"]):
            show_text(option, 0, 50 - i * 30, 14)
        
        show_text("按 A 或 B 选择答案", 0, -100, 14, "gray")
        show_text("按 N 下一题", 0, -130, 14, "gray")
        
        # 显示正确答案（仅在回答后）
        if current_question in answered_questions:
            result = "正确" if questions[current_question]["answer"] == questions[current_question]["user_answer"] else "错误"
            color = "green" if result == "正确" else "red"
            show_text(f"你的答案: {questions[current_question]['user_answer']}, 结果: {result}", 0, -160, 14, color)
            show_text(f"解释: {questions[current_question]['explanation']}", 0, -180, 12, "purple")
    else:
        show_text("竞答结束！", 0, 100, 20, "green")
        show_text(f"正确题数：{correct_count}/{len(questions)}", 0, 50, 16)
        show_text("按 M 返回主菜单", 0, -100, 14, "gray")
        
        # 根据正确数显示奖牌
        for i in range(correct_count):
            if i < len(medals):
                medals[i].showturtle()

# 分类游戏部分
energy_objects = []
energy_types = []  # 1-新能源，2-常规能源

class EnergyObject(turtle.Turtle):
    def __init__(self, name, energy_type, x, y):
        super().__init__()
        self.name = name
        self.energy_type = energy_type  # 1-新能源，2-常规能源
        self.shape("square")
        if energy_type == 1:
            self.color("green")
        else:
            self.color("red")
        self.penup()
        self.goto(x, y)
        self.shapesize(2)
        
        # 保存原始位置
        self.original_x = x
        self.original_y = y

# 存储正确分类的数量
correct_classifications = 0


def setup_classification_game():
    global energy_objects, energy_types, correct_classifications
    
    # 清除之前的游戏对象
    for obj in energy_objects:
        obj.hideturtle()
    
    energy_objects = []
    energy_types = []
    correct_classifications = 0
    
    # 创建能源对象
    energies = [
        {"name": "太阳能板", "type": 1},
        {"name": "风车", "type": 1},
        {"name": "水坝", "type": 1},
        {"name": "煤炭", "type": 2},
        {"name": "石油", "type": 2},
        {"name": "天然气", "type": 2}
    ]
    
    # 随机打乱顺序
    random.shuffle(energies)
    
    # 创建对象
    positions = [(-250, 50), (-150, 50), (-50, 50), (50, 50), (150, 50), (250, 50)]
    for i, energy in enumerate(energies):
        obj = EnergyObject(energy["name"], energy["type"], positions[i][0], positions[i][1])
        energy_objects.append(obj)
        energy_types.append(energy["type"])
        
        # 绑定拖拽事件
        obj.ondrag(lambda x, y, obj=obj: drag_object(obj, x, y))
        obj.onrelease(lambda x, y, obj=obj: drop_object(obj, x, y))

def classification_game():
    global correct_classifications
    
    clear_screen()
    show_text("新能源分类游戏", 0, 250, 24, "darkblue")
    show_text("将新能源拖到绿箱，常规能源拖到红箱", 0, 200, 16, "gray")
    
    # 显示箱子
    renewable_box.showturtle()
    fossil_box.showturtle()
    
    # 显示箱子标签（使用show_text函数确保文本显示）
    show_text("新能源箱", renewable_box.xcor(), renewable_box.ycor() - 70, 14, "black")
    show_text("常规能源箱", fossil_box.xcor(), fossil_box.ycor() - 70, 14, "black")
    
    # 设置分类游戏
    setup_classification_game()
    
    # 显示分类计数
    show_text(f"正确分类: {correct_classifications}/6", 0, -200, 16, "blue")
    
    show_text("按 R 重新开始游戏", 0, -230, 14, "gray")
    show_text("按M键返回主菜单", 0, -250, 14, "gray")

# 拖拽和释放函数
def drag_object(obj, x, y):
    obj.ondrag(None)  # 禁用当前拖拽以避免冲突
    obj.goto(x, y)
    obj.ondrag(lambda x, y: drag_object(obj, x, y))


def drop_object(obj, x, y):
    global correct_classifications
    
    # 检查是否放入正确的箱子
    renewable_dist = renewable_box.distance(x, y)
    fossil_dist = fossil_box.distance(x, y)
    
    if renewable_dist < fossil_dist and renewable_dist < 50:  # 放入新能源箱
        if obj.energy_type == 1:  # 新能源，正确分类
            obj.hideturtle()  # 隐藏正确分类的对象
            correct_classifications += 1
            show_text("分类正确！", 0, -150, 16, "green")
        else:  # 常规能源放入新能源箱，错误
            obj.goto(obj.original_x, obj.original_y)  # 返回原位
            show_text("分类错误！", 0, -150, 16, "red")
    elif fossil_dist < renewable_dist and fossil_dist < 50:  # 放入常规能源箱
        if obj.energy_type == 2:  # 常规能源，正确分类
            obj.hideturtle()  # 隐藏正确分类的对象
            correct_classifications += 1
            show_text("分类正确！", 0, -150, 16, "green")
        else:  # 新能源放入常规能源箱，错误
            obj.goto(obj.original_x, obj.original_y)  # 返回原位
            show_text("分类错误！", 0, -150, 16, "red")
    else:  # 没有放入任何箱子，返回原位
        obj.goto(obj.original_x, obj.original_y)
    
    # 更新分类计数显示
    pen.goto(0, -200)
    pen.color("white")
    pen.write(f"正确分类: {correct_classifications}/6", align="center", font=("Arial", 16, "normal"))
    pen.color("blue")
    pen.write(f"正确分类: {correct_classifications}/6", align="center", font=("Arial", 16, "normal"))
    
    # 检查是否全部分类完成
    if correct_classifications == 6:
        show_text("全部分类完成！", 0, -180, 20, "green")
        # 增加正确计数以获得奖牌
        global correct_count
        if game_mode == 3:
            correct_count += 1
            # 由于分类完成，再增加一些分数
            correct_count += 1

# 太阳能行驶游戏
class Obstacle(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.color("gray")
        self.penup()
        self.goto(x, y)
        self.shapesize(1.5)

obstacles = []


def setup_drive_game():
    global obstacles
    
    # 清除之前的障碍物
    for obs in obstacles:
        obs.hideturtle()
    obstacles = []
    
    # 创建一些障碍物
    obstacle_positions = [(-200, -100), (100, -50), (-50, 100), (200, 0)]
    for pos in obstacle_positions:
        obs = Obstacle(pos[0], pos[1])
        obstacles.append(obs)

def solar_drive_game():
    global car
    
    clear_screen()
    show_text("太阳能行驶游戏", 0, 250, 24, "darkblue")
    show_text("使用方向键控制汽车", 0, 200, 16, "gray")
    show_text("靠近太阳获取能量，能量充足时行驶更快", 0, 180, 14, "gray")
    show_text("避开障碍物，收集阳光", 0, 160, 14, "gray")
    
    # 显示能量条
    pen.goto(-100, -250)
    pen.color("black")
    pen.pendown()
    pen.goto(100, -250)
    pen.penup()
    
    pen.goto(-100, -245)
    pen.pendown()
    if car.energy_level > 30:
        pen.color("green")
    else:
        pen.color("red")
    pen.goto(-100 + car.energy_level * 2, -245)
    pen.penup()
    
    show_text(f"能量: {car.energy_level}%", 0, -270, 14)
    
    # 显示汽车和太阳
    car.showturtle()
    sun.showturtle()
    
    # 显示障碍物
    for obs in obstacles:
        obs.showturtle()
    
    # 显示控制说明
    show_text("按E键增加能量", 0, -290, 12, "gray")
    show_text("按M键返回主菜单", 0, -310, 12, "gray")


def update_drive_game():
    global car
    
    if game_mode == 4:
        # 根据与太阳的距离调整能量
        try:
            distance_to_sun = car.distance(sun)
            if distance_to_sun < 80 and car.energy_level < 100:
                car.energy_level = min(100, car.energy_level + 0.5)
            elif distance_to_sun > 200 and car.energy_level > 0:
                car.energy_level = max(0, car.energy_level - 0.2)
            
            # 检查是否碰到障碍物
            for obs in obstacles:
                if car.distance(obs) < 30:
                    # 碰到障碍物，能量减少
                    car.energy_level = max(0, car.energy_level - 5)
                    show_text("碰到障碍物！", 0, -150, 16, "red")
                    screen.ontimer(lambda: clear_message(-150), 1000)
            
            # 更新显示
            solar_drive_game()
        except:
            # 如果出现任何异常，就不再更新
            pass


def clear_message(y):
    pen.goto(0, y)
    pen.color("lightblue")
    pen.write("碰到障碍物！", align="center", font=("Arial", 16, "normal"))
    pen.color("black")


def collect_energy():
    global car
    if game_mode == 4:
        car.energy_level = min(100, car.energy_level + 10)
        show_text("能量增加！", 0, -150, 16, "green")
        screen.ontimer(lambda: clear_message(-150), 1000)
        solar_drive_game()

# 主菜单
def show_menu():
    clear_screen()
    show_text("新能源革命", 0, 150, 30, "darkgreen")
    show_text("1. 新能源介绍", 0, 50, 20)
    show_text("2. 知识竞答", 0, 0, 20)
    show_text("3. 分类游戏", 0, -50, 20)
    show_text("4. 太阳能行驶", 0, -100, 20)
    show_text("按数字键选择功能", 0, -200, 16, "gray")

# 按键响应函数
def next_energy():
    global energy_introduce_num
    if game_mode == 1:
        energy_introduce_num = (energy_introduce_num % 5) + 1
        energy_introduction()

def next_question():
    global current_question
    if game_mode == 2:
        current_question += 1
        knowledge_quiz()

def answer_a():
    global correct_count
    if game_mode == 2 and current_question < len(questions):
        questions[current_question]["user_answer"] = "A"
        if questions[current_question]["answer"] == "A":
            if current_question not in answered_questions:
                correct_count += 1
                answered_questions.add(current_question)
            show_text("正确！", 0, -150, 16, "green")
        else:
            show_text("错误！", 0, -150, 16, "red")
        screen.ontimer(lambda: knowledge_quiz(), 1500)

def answer_b():
    global correct_count
    if game_mode == 2 and current_question < len(questions):
        questions[current_question]["user_answer"] = "B"
        if questions[current_question]["answer"] == "B":
            if current_question not in answered_questions:
                correct_count += 1
                answered_questions.add(current_question)
            show_text("正确！", 0, -150, 16, "green")
        else:
            show_text("错误！", 0, -150, 16, "red")
        screen.ontimer(lambda: knowledge_quiz(), 1500)

def reset_game():
    global game_mode, energy_introduce_num, current_question, correct_count
    game_mode = 0
    show_menu()

def start_introduction():
    global game_mode
    game_mode = 1
    energy_introduce_num = 1
    energy_introduction()

def start_quiz():
    global game_mode, current_question
    game_mode = 2
    current_question = 0
    knowledge_quiz()

def start_classification():
    global game_mode
    game_mode = 3
    classification_game()

def start_drive():
    global game_mode
    game_mode = 4
    solar_drive_game()

def go_to_menu():
    global game_mode
    game_mode = 0
    show_menu()

# 克隆奖牌机制
def update_medals():
    global medal_count
    # 根据正确数和奖牌数的对比，克隆补充奖牌
    if correct_count > medal_count:
        for i in range(medal_count, correct_count):
            if i < len(medals):
                medals[i].showturtle()
        medal_count = correct_count
    elif correct_count < medal_count:
        # 如果正确数减少，隐藏多余的奖牌
        for i in range(correct_count, medal_count):
            if i < len(medals):
                medals[i].hideturtle()
        medal_count = correct_count
    
    # 实现克隆机制：当奖牌少于正确数时，补充奖牌
    # 这里我们通过显示预先创建的奖牌来模拟克隆效果
    if medal_count < correct_count:
        for i in range(medal_count):
            if i < len(medals):
                medals[i].showturtle()
        medal_count = correct_count

# 拖拽功能
def drag_object(x, y):
    # 检测是否有对象被拖拽
    for obj in energy_objects:
        if obj.distance(x, y) < 30:
            obj.ondrag(None)  # 禁用当前拖拽以避免冲突
            obj.goto(x, y)
            # 检查是否放入正确的箱子
            if game_mode == 3:
                if renewable_box.distance(x, y) < 50 and obj.energy_type == 1:
                    # 正确放入新能源箱
                    obj.hideturtle()
                    show_text("分类正确！", 0, -200, 16, "green")
                elif fossil_box.distance(x, y) < 50 and obj.energy_type == 2:
                    # 正确放入常规能源箱
                    obj.hideturtle()
                    show_text("分类正确！", 0, -200, 16, "green")
                elif renewable_box.distance(x, y) < 50 and obj.energy_type == 2:
                    # 错误放入新能源箱
                    show_text("分类错误！", 0, -200, 16, "red")
                elif fossil_box.distance(x, y) < 50 and obj.energy_type == 1:
                    # 错误放入常规能源箱
                    show_text("分类错误！", 0, -200, 16, "red")
            obj.ondrag(drag_object)

# 汽车移动控制
def move_up():
    if game_mode == 4:
        y = car.ycor()
        if y < 200:
            car.sety(y + 10)
            # 根据与太阳的距离调整能量
            distance_to_sun = car.distance(sun)
            if distance_to_sun < 100 and car.energy_level < 100:
                car.energy_level = min(100, car.energy_level + 2)
            elif distance_to_sun > 200 and car.energy_level > 0:
                car.energy_level = max(0, car.energy_level - 1)
            solar_drive_game()

def move_down():
    if game_mode == 4:
        y = car.ycor()
        if y > -250:
            car.sety(y - 10)
            # 根据与太阳的距离调整能量
            distance_to_sun = car.distance(sun)
            if distance_to_sun < 100 and car.energy_level < 100:
                car.energy_level = min(100, car.energy_level + 2)
            elif distance_to_sun > 200 and car.energy_level > 0:
                car.energy_level = max(0, car.energy_level - 1)
            solar_drive_game()

def move_left():
    if game_mode == 4:
        x = car.xcor()
        if x > -350:
            car.setx(x - 10)
            # 根据与太阳的距离调整能量
            distance_to_sun = car.distance(sun)
            if distance_to_sun < 100 and car.energy_level < 100:
                car.energy_level = min(100, car.energy_level + 2)
            elif distance_to_sun > 200 and car.energy_level > 0:
                car.energy_level = max(0, car.energy_level - 1)
            solar_drive_game()

def move_right():
    if game_mode == 4:
        x = car.xcor()
        if x < 350:
            car.setx(x + 10)
            # 根据与太阳的距离调整能量
            distance_to_sun = car.distance(sun)
            if distance_to_sun < 100 and car.energy_level < 100:
                car.energy_level = min(100, car.energy_level + 2)
            elif distance_to_sun > 200 and car.energy_level > 0:
                car.energy_level = max(0, car.energy_level - 1)
            solar_drive_game()

# 设置按键监听
screen.listen()
screen.onkey(next_energy, "space")
screen.onkey(next_question, "n")
screen.onkey(answer_a, "a")
screen.onkey(answer_b, "b")
screen.onkey(go_to_menu, "m")  # 统一的返回主菜单功能
screen.onkey(start_introduction, "1")
screen.onkey(start_quiz, "2")
screen.onkey(start_classification, "3")
screen.onkey(start_drive, "4")
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(collect_energy, "e")  # 按E收集能量
screen.onkey(lambda: setup_drive_game(), "r")  # 按R重新开始驾驶游戏

# 为能源对象设置拖拽
for obj in energy_objects:
    obj.ondrag(drag_object)

# 初始显示菜单
show_menu()

# 主循环
def game_loop():
    # 更新奖牌显示
    update_medals()
    
    # 根据游戏模式更新显示
    if game_mode == 2:
        # 在问答环节中，如果回答后需要更新显示
        pass
    elif game_mode == 4:
        # 在驾驶模式下，持续更新游戏状态
        try:
            update_drive_game()
        except:
            # 如果出现任何异常，就跳过这次更新
            pass
    
    screen.ontimer(game_loop, 100)

game_loop()

# 保持窗口开启
turtle.mainloop()

"""
作品说明：

1. 新能源介绍：按空格键切换不同新能源介绍（太阳能、风能、水能、地热能、生物质能）
2. 知识竞答：按数字键2进入，使用A/B键答题，N键下一题
3. 分类游戏：按数字键3进入，拖拽能源对象到正确的箱子中
4. 太阳能行驶：按数字键4进入，使用方向键控制汽车，靠近太阳获取能量，避开障碍物

得意之处：
1. 每个能源角色根据“能源介绍编号”判断是否出现
2. 能源碰到箱子后通过造型编号判断是否进入正确箱子
3. 通过奖牌数和正确数对比，当奖牌少于正确数量时会显示相应数量的奖牌
"""