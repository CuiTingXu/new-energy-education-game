# -*- coding: utf-8 -*-
"""
作品名称：新能源革命（PGZRun游戏版本）
作者：杨丰睿
班级：四年级（3）班 重庆市江北区鸿恩实验学校
创作说明：通过三个部分介绍新能源，包括新能源介绍、知识竞答和分类游戏
"""

import pgzrun
import random

# 游戏设置
WIDTH = 800
HEIGHT = 600

# 全局变量
game_mode = 0  # 0-主菜单，1-介绍，2-问答，3-分类游戏，4-太阳能行驶
energy_introduce_num = 1  # 能源介绍编号
correct_count = 0  # 正确答题数
medal_count = 0  # 奖牌数
current_question = 0

# 新能源介绍角色
solar_actor = Actor('sun', pos=(-200, 100))
solar_actor.hide()

wind_actor = Actor('alien', pos=(-100, 100))
wind_actor.hide()

water_actor = Actor('alien', pos=(0, 100))
water_actor.hide()

# 问答部分
questions = [
    {"question": "太阳能是可再生能源吗？", "options": ["A. 是", "B. 否"], "answer": "A", "explanation": "太阳能是来自太阳的能量，可以持续利用，是可再生能源。"},
    {"question": "风能发电需要什么？", "options": ["A. 风力", "B. 水流"], "answer": "A", "explanation": "风能发电利用风力驱动风车带动发电机发电。"},
    {"question": "以下哪个是新能源？", "options": ["A. 煤炭", "B. 太阳能"], "answer": "B", "explanation": "太阳能是新能源，煤炭是传统化石能源。"},
    {"question": "新能源对环境有什么好处？", "options": ["A. 污染大", "B. 清洁环保"], "answer": "B", "explanation": "新能源如太阳能、风能等，使用过程中不产生污染，非常环保。"},
    {"question": "水能属于哪种能源？", "options": ["A. 可再生能源", "B. 不可再生能源"], "answer": "A", "explanation": "水能利用水流的动能发电，只要有水循环，就能持续产生能量。"}
]

# 用于跟踪已回答的问题
answered_questions = set()

# 分类游戏相关
energy_objects = []
renewable_box = Rect(WIDTH//2 - 200, HEIGHT - 150, 120, 120)
fossil_box = Rect(WIDTH//2 + 80, HEIGHT - 150, 120, 120)
correct_classifications = 0

# 汽车和太阳能游戏相关
car_actor = Actor('alien', pos=(WIDTH//2, HEIGHT - 100))
sun_actor = Actor('sun', pos=(WIDTH//2, 50))
car_energy = 100
obstacles = []

# 奖牌
medals = []
for i in range(5):
    medal = Actor('star', pos=(100 + i * 100, 50))
    medal.hide()
    medals.append(medal)

def draw():
    screen.fill((135, 206, 250))  # 天空蓝背景
    
    if game_mode == 0:
        draw_menu()
    elif game_mode == 1:
        draw_introduction()
    elif game_mode == 2:
        draw_quiz()
    elif game_mode == 3:
        draw_classification_game()
    elif game_mode == 4:
        draw_drive_game()

def draw_menu():
    screen.draw.text("新能源革命", (WIDTH//2 - 100, HEIGHT//2 - 150), fontsize=40, color="darkgreen")
    screen.draw.text("1. 新能源介绍", (WIDTH//2 - 80, HEIGHT//2 - 50), fontsize=24, color="black")
    screen.draw.text("2. 知识竞答", (WIDTH//2 - 80, HEIGHT//2 - 10), fontsize=24, color="black")
    screen.draw.text("3. 分类游戏", (WIDTH//2 - 80, HEIGHT//2 + 30), fontsize=24, color="black")
    screen.draw.text("4. 太阳能行驶", (WIDTH//2 - 80, HEIGHT//2 + 70), fontsize=24, color="black")
    screen.draw.text("按数字键选择功能", (WIDTH//2 - 100, HEIGHT//2 + 130), fontsize=16, color="gray")

def draw_introduction():
    screen.draw.text("新能源介绍", (WIDTH//2 - 80, 50), fontsize=30, color="darkblue")
    
    # 根据编号显示对应的能源
    if energy_introduce_num == 1:
        solar_actor.draw()
        screen.draw.text("太阳能 - 清洁可再生的能源", (WIDTH//2 - 150, 100), fontsize=20, color="orange")
        screen.draw.text("太阳能是来自太阳的能量，", (WIDTH//2 - 150, 140), fontsize=16, color="black")
        screen.draw.text("通过太阳能板转换为电能，", (WIDTH//2 - 150, 170), fontsize=16, color="black")
        screen.draw.text("是一种清洁、可再生的能源。", (WIDTH//2 - 150, 200), fontsize=16, color="black")
    elif energy_introduce_num == 2:
        wind_actor.draw()
        screen.draw.text("风能 - 利用风力发电", (WIDTH//2 - 150, 100), fontsize=20, color="green")
        screen.draw.text("风能是利用风力驱动风车", (WIDTH//2 - 150, 140), fontsize=16, color="black")
        screen.draw.text("带动发电机产生电能，", (WIDTH//2 - 150, 170), fontsize=16, color="black")
        screen.draw.text("是一种环保的可再生能源。", (WIDTH//2 - 150, 200), fontsize=16, color="black")
    elif energy_introduce_num == 3:
        water_actor.draw()
        screen.draw.text("水能 - 利用水流发电", (WIDTH//2 - 150, 100), fontsize=20, color="blue")
        screen.draw.text("水能利用水流的动能", (WIDTH//2 - 150, 140), fontsize=16, color="black")
        screen.draw.text("推动水轮机发电，", (WIDTH//2 - 150, 170), fontsize=16, color="black")
        screen.draw.text("是一种稳定可靠的可再生能源。", (WIDTH//2 - 150, 200), fontsize=16, color="black")
    elif energy_introduce_num == 4:
        screen.draw.text("地热能 - 地球内部的热能", (WIDTH//2 - 150, 100), fontsize=20, color="orange")
        screen.draw.text("地热能是来自地球内部的热能，", (WIDTH//2 - 150, 140), fontsize=16, color="black")
        screen.draw.text("可用于供暖和发电，", (WIDTH//2 - 150, 170), fontsize=16, color="black")
        screen.draw.text("是一种稳定的可再生能源。", (WIDTH//2 - 150, 200), fontsize=16, color="black")
    elif energy_introduce_num == 5:
        screen.draw.text("生物质能 - 有机物转化的能源", (WIDTH//2 - 150, 100), fontsize=20, color="brown")
        screen.draw.text("生物质能是通过生物质", (WIDTH//2 - 150, 140), fontsize=16, color="black")
        screen.draw.text("如植物、动物废料等转化的能源，", (WIDTH//2 - 150, 170), fontsize=16, color="black")
        screen.draw.text("是一种可再生的清洁能源。", (WIDTH//2 - 150, 200), fontsize=16, color="black")
    
    # 显示导航信息
    screen.draw.text("按空格键继续下一个能源介绍", (WIDTH//2 - 150, HEIGHT - 100), fontsize=16, color="gray")
    screen.draw.text("按M键返回主菜单", (WIDTH//2 - 100, HEIGHT - 70), fontsize=16, color="gray")

def draw_quiz():
    screen.draw.text("新能源知识竞答", (WIDTH//2 - 100, 50), fontsize=30, color="darkblue")
    screen.draw.text(f"题目 {current_question + 1}/{len(questions)}", (WIDTH//2 - 80, 90), fontsize=18, color="gray")
    
    if current_question < len(questions):
        q = questions[current_question]
        screen.draw.text(q["question"], (WIDTH//2 - 200, 140), fontsize=18, color="black")
        
        for i, option in enumerate(q["options"]):
            screen.draw.text(option, (WIDTH//2 - 200, 180 + i * 40), fontsize=16, color="black")
        
        screen.draw.text("按 A 或 B 选择答案", (WIDTH//2 - 120, HEIGHT - 120), fontsize=16, color="gray")
        screen.draw.text("按 N 下一题", (WIDTH//2 - 60, HEIGHT - 90), fontsize=16, color="gray")
        
        # 显示正确答案（仅在回答后）
        if current_question in answered_questions:
            result = "正确" if questions[current_question]["answer"] == questions[current_question]["user_answer"] else "错误"
            color = "green" if result == "正确" else "red"
            screen.draw.text(f"你的答案: {questions[current_question]['user_answer']}, 结果: {result}", 
                            (WIDTH//2 - 180, HEIGHT - 160), fontsize=16, color=color)
            screen.draw.text(f"解释: {questions[current_question]['explanation']}", 
                            (WIDTH//2 - 200, HEIGHT - 190), fontsize=14, color="purple")
    else:
        screen.draw.text("竞答结束！", (WIDTH//2 - 60, 140), fontsize=24, color="green")
        screen.draw.text(f"正确题数：{correct_count}/{len(questions)}", (WIDTH//2 - 100, 180), fontsize=18, color="black")
        screen.draw.text("按 M 返回主菜单", (WIDTH//2 - 100, HEIGHT - 100), fontsize=16, color="gray")

def draw_classification_game():
    screen.draw.text("新能源分类游戏", (WIDTH//2 - 100, 50), fontsize=30, color="darkblue")
    screen.draw.text("将新能源拖到绿箱，常规能源拖到红箱", (WIDTH//2 - 180, 100), fontsize=16, color="gray")
    
    # 绘制箱子
    screen.draw.filled_rect(renewable_box, (0, 255, 0))  # 绿色箱子 - 新能源
    screen.draw.filled_rect(fossil_box, (255, 0, 0))     # 红色箱子 - 常规能源
    
    # 绘制箱子标签
    screen.draw.text("新能源箱", (renewable_box.centerx - 30, renewable_box.centery - 10), fontsize=14, color="white")
    screen.draw.text("常规能源箱", (fossil_box.centerx - 40, fossil_box.centery - 10), fontsize=14, color="white")
    
    # 绘制能源对象
    for obj in energy_objects:
        obj['actor'].draw()
    
    # 显示分类计数
    screen.draw.text(f"正确分类: {correct_classifications}/6", (WIDTH//2 - 80, HEIGHT - 200), fontsize=16, color="blue")
    screen.draw.text("按 R 重新开始游戏", (WIDTH//2 - 100, HEIGHT - 150), fontsize=14, color="gray")
    screen.draw.text("按M键返回主菜单", (WIDTH//2 - 100, HEIGHT - 120), fontsize=14, color="gray")

def draw_drive_game():
    screen.draw.text("太阳能行驶游戏", (WIDTH//2 - 100, 50), fontsize=30, color="darkblue")
    screen.draw.text("使用方向键控制汽车", (WIDTH//2 - 120, 100), fontsize=16, color="gray")
    screen.draw.text("靠近太阳获取能量，能量充足时行驶更快", (WIDTH//2 - 180, 130), fontsize=14, color="gray")
    screen.draw.text("避开障碍物，收集阳光", (WIDTH//2 - 120, 160), fontsize=14, color="gray")
    
    # 绘制能量条
    screen.draw.rect(Rect(300, HEIGHT - 50, 200, 20), (0, 0, 0))  # 能量条背景
    energy_width = int(200 * car_energy / 100)
    if car_energy > 30:
        screen.draw.filled_rect(Rect(300, HEIGHT - 50, energy_width, 20), (0, 255, 0))  # 绿色能量
    else:
        screen.draw.filled_rect(Rect(300, HEIGHT - 50, energy_width, 20), (255, 0, 0))  # 红色能量
    screen.draw.text(f"能量: {int(car_energy)}%", (WIDTH//2 - 30, HEIGHT - 80), fontsize=14, color="black")
    
    # 绘制汽车和太阳
    car_actor.draw()
    sun_actor.draw()
    
    # 绘制障碍物
    for obs in obstacles:
        obs.draw()
    
    # 显示控制说明
    screen.draw.text("按E键增加能量", (WIDTH//2 - 80, HEIGHT - 120), fontsize=12, color="gray")
    screen.draw.text("按M键返回主菜单", (WIDTH//2 - 100, HEIGHT - 100), fontsize=12, color="gray")

def update():
    global car_energy
    if game_mode == 4:
        # 更新驾驶游戏状态
        # 根据与太阳的距离调整能量
        distance_to_sun = ((car_actor.x - sun_actor.x)**2 + (car_actor.y - sun_actor.y)**2)**0.5
        if distance_to_sun < 80 and car_energy < 100:
            car_energy = min(100, car_energy + 0.5)
        elif distance_to_sun > 200 and car_energy > 0:
            car_energy = max(0, car_energy - 0.2)
        
        # 检查是否碰到障碍物
        for obs in obstacles:
            distance_to_obs = ((car_actor.x - obs.x)**2 + (car_actor.y - obs.y)**2)**0.5
            if distance_to_obs < 30:
                # 碰到障碍物，能量减少
                car_energy = max(0, car_energy - 5)

def on_key_down(key):
    global game_mode, energy_introduce_num, current_question, correct_count, correct_classifications
    
    if key == keys.M:
        game_mode = 0
        current_question = 0
        correct_classifications = 0
    elif key == keys.K_1:
        if game_mode == 0:
            game_mode = 1
            energy_introduce_num = 1
    elif key == keys.K_2:
        if game_mode == 0:
            game_mode = 2
            current_question = 0
    elif key == keys.K_3:
        if game_mode == 0:
            game_mode = 3
            setup_classification_game()
    elif key == keys.K_4:
        if game_mode == 0:
            game_mode = 4
            setup_drive_game()
    elif key == keys.SPACE:
        if game_mode == 1:
            energy_introduce_num = (energy_introduce_num % 5) + 1
    elif key == keys.N:
        if game_mode == 2:
            current_question += 1
    elif key == keys.A:
        if game_mode == 2 and current_question < len(questions):
            questions[current_question]["user_answer"] = "A"
            if questions[current_question]["answer"] == "A":
                if current_question not in answered_questions:
                    correct_count += 1
                    answered_questions.add(current_question)
    elif key == keys.B:
        if game_mode == 2 and current_question < len(questions):
            questions[current_question]["user_answer"] = "B"
            if questions[current_question]["answer"] == "B":
                if current_question not in answered_questions:
                    correct_count += 1
                    answered_questions.add(current_question)
    elif key == keys.R:
        if game_mode == 3:
            setup_classification_game()
    elif key == keys.E:
        if game_mode == 4:
            car_energy = min(100, car_energy + 10)

def on_mouse_down(pos):
    global correct_classifications
    if game_mode == 3:
        # 检查是否有能源对象被点击
        for obj in energy_objects:
            if obj['actor'].collidepoint(pos):
                obj['dragging'] = True
                obj['offset_x'] = obj['actor'].x - pos[0]
                obj['offset_y'] = obj['actor'].y - pos[1]

def on_mouse_up(pos):
    global correct_classifications
    if game_mode == 3:
        # 检查是否将对象放入了正确的箱子
        for obj in energy_objects:
            if obj.get('dragging', False):
                obj['dragging'] = False
                # 检查是否放入正确的箱子
                renewable_dist = ((obj['actor'].x - renewable_box.centerx)**2 + 
                                 (obj['actor'].y - renewable_box.centery)**2)**0.5
                fossil_dist = ((obj['actor'].x - fossil_box.centerx)**2 + 
                              (obj['actor'].y - fossil_box.centery)**2)**0.5
                
                if renewable_dist < fossil_dist and renewable_dist < 100:  # 放入新能源箱
                    if obj['type'] == 1:  # 新能源，正确分类
                        obj['actor'].pos = (-1000, -1000)  # 移出屏幕
                        correct_classifications += 1
                    else:  # 常规能源放入新能源箱，错误
                        obj['actor'].pos = obj['original_pos']  # 返回原位
                elif fossil_dist < renewable_dist and fossil_dist < 100:  # 放入常规能源箱
                    if obj['type'] == 2:  # 常规能源，正确分类
                        obj['actor'].pos = (-1000, -1000)  # 移出屏幕
                        correct_classifications += 1
                    else:  # 新能源放入常规能源箱，错误
                        obj['actor'].pos = obj['original_pos']  # 返回原位
                else:  # 没有放入任何箱子，返回原位
                    obj['actor'].pos = obj['original_pos']

def on_mouse_move(pos):
    if game_mode == 3:
        # 更新被拖拽的对象位置
        for obj in energy_objects:
            if obj.get('dragging', False):
                obj['actor'].x = pos[0] + obj['offset_x']
                obj['actor'].y = pos[1] + obj['offset_y']

def setup_classification_game():
    global energy_objects, correct_classifications
    correct_classifications = 0
    
    # 创建能源对象
    energies = [
        {"name": "太阳能板", "type": 1, "pos": (100, 100)},
        {"name": "风车", "type": 1, "pos": (200, 100)},
        {"name": "水坝", "type": 1, "pos": (300, 100)},
        {"name": "煤炭", "type": 2, "pos": (500, 100)},
        {"name": "石油", "type": 2, "pos": (600, 100)},
        {"name": "天然气", "type": 2, "pos": (700, 100)}
    ]
    
    energy_objects = []
    for energy in energies:
        actor = Actor('alien', pos=energy["pos"])
        obj = {
            "name": energy["name"],
            "type": energy["type"],
            "actor": actor,
            "original_pos": energy["pos"]
        }
        energy_objects.append(obj)

def setup_drive_game():
    global obstacles, car_energy
    car_energy = 100
    
    # 创建一些障碍物
    obstacles.clear()
    obstacle_positions = [(200, 300), (600, 200), (400, 400), (700, 350)]
    for pos in obstacle_positions:
        obs = Actor('bomb', pos=pos)
        obstacles.append(obs)

def on_key_up(key):
    if key == keys.UP:
        if game_mode == 4:
            car_actor.y = max(50, car_actor.y - 10)
    elif key == keys.DOWN:
        if game_mode == 4:
            car_actor.y = min(HEIGHT - 50, car_actor.y + 10)
    elif key == keys.LEFT:
        if game_mode == 4:
            car_actor.x = max(50, car_actor.x - 10)
    elif key == keys.RIGHT:
        if game_mode == 4:
            car_actor.x = min(WIDTH - 50, car_actor.x + 10)

# 启动游戏
pgzrun.go()