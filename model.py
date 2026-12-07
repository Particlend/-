import time
import random

robot_state = {
    "status": "Готовит заказ",
    "current_order": [{"Максим":["пицца", "бургер"]}, {"Алиса":["", "что то еще"]}],
    "completed_orders": '0'
}

def is_robot_work():
    rand_chance = random.randint(1, 10)

    if rand_chance == 2:
        robot_state["status"] = "робот сломался"
    else:
        robot_state["status"] = "робот работает"

def do_order():
    if robot_state["status"] == "Готовит заказ":
        if robot_state["status"] == "робот работает":
            for i in robot_state["current_order"]:
                for name, order in i.items():
                    print(f"заказ {order}, для {name} готов")
        elif robot_state["status"] == "робот сломался":
            print("робот сломался подождите 10 секунд")
            time.sleep(10)
            

    if robot_state["status"] == "Ожидает заказ":
        print("Нету активных заказов")
