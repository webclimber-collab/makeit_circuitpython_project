import board
import digitalio
import time
import random

# 線香花火のようにランダムに光るプログラム
# 3つのLEDが、強弱を変えながら点滅します。
# 対象ボード: Raspberry Pi Pico 2 / CircuitPython
# ライセンス: MITライセンス（自由に使ってください）

# LEDを操作するための道具（モジュール）を用意します
led1 = digitalio.DigitalInOut(board.GP2)
led1.direction = digitalio.Direction.OUTPUT

led2 = digitalio.DigitalInOut(board.GP3)
led2.direction = digitalio.Direction.OUTPUT

led3 = digitalio.DigitalInOut(board.GP4)
led3.direction = digitalio.Direction.OUTPUT

# LEDのリスト（バケツ）に、3つのLEDをまとめて入れます
leds = [led1, led2, led3]

# 線香花火のような不規則な点滅を繰り返します
while True:
    # 3つのLEDを順番に、ランダムな強さで点滅させます
    for i in range(3):
        # ランダムな時間だけ点灯させます（線香花火の光り方）
        leds[i].value = True
        wait_time = random.uniform(0.1, 0.5)
        time.sleep(wait_time)
        
        # 一瞬だけ点滅（チカッとする）
        leds[i].value = False
        time.sleep(0.1)
        
        # また点灯させます
        leds[i].value = True
        time.sleep(random.uniform(0.1, 0.3))
        
        # 消します
        leds[i].value = False
        time.sleep(0.1)

    # 全体の動きを少しだけ待つ
    time.sleep(0.2)