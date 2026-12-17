###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch04-03-fireworks.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: ランダムに花火を打ち上げるプログラムです
###########################################################

# --- 今回使用するモジュール（道具） ---
import board # 基板（ボード）のピンを操作するためのモジュール
import pwmio # PWM（パルス幅変調）でLEDを光らせるためのモジュール
import random # くじ引きのようにランダムな数を出すためのモジュール
import time # 時間を計る（待機する）ためのモジュール

# LEDをPWMで使えるように準備する
# LED_PINS という定数（鍵をかけられる金庫）に、使うピンを入れておく
LED_PINS = [board.GP2, board.GP3, board.GP4]
leds = []
for pin in LED_PINS:
    led = pwmio.PWMOut(pin, frequency=1000, duty_cycle=0)
    leds.append(led)

# PWMの最大値（いちばん明るい状態）を入れた定数（鍵をかけられる金庫）
BRIGHTEST = 65535


# 花火を1発打ち上げる
def firework():
    # どのLEDが打ち上がるか、くじ引きで決める
    led = random.choice(leds)
    # パッと強く光る（明るさも毎回ちがう）
    led.duty_cycle = random.randint(20000, BRIGHTEST)
    # 今の明るさを変数（バケツ）に入れて、少しずつ小さくしていく
    brightness = led.duty_cycle
    while brightness > 200:
        brightness = int(brightness * 0.75)
        led.duty_cycle = brightness
        time.sleep(0.05)
    # 最後はきちんと消す
    led.duty_cycle = 0


# 大きな花火：3つ全部をいっしょに光らせる
def big_firework():
    # 3つ全部を一斉に最大まで光らせる
    for led in leds:
        led.duty_cycle = BRIGHTEST
    # 今の明るさを変数（バケツ）に入れて、少しずつ小さくしていく
    brightness = BRIGHTEST
    while brightness > 200:
        brightness = int(brightness * 0.8)
        for led in leds:
            led.duty_cycle = brightness
        time.sleep(0.06)
    # 最後はきちんと消す
    for led in leds:
        led.duty_cycle = 0


while True:
    # 5回に1回くらい、大きな花火を打ち上げる
    if random.randint(1, 5) == 1:
        big_firework()
    else:
        firework()
    # 次の打ち上げまで少し休む（休む長さもくじ引き、1〜7を10で割るので 0.1〜0.7秒）
    time.sleep(random.randint(1, 7) / 10)
