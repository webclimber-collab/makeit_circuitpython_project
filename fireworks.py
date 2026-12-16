###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: fireworks.py
# 対象ボード: Raspberry pi pico / pico 2
# このプログラムは: 3つのLEDを花火のようにふわっと光らせる
###########################################################

# --- 今回使用するモジュール（道具） ---
import board # 基板（ボード）のピンを操作するためのモジュール
import pwmio # PWM（パルス幅変調）でLEDを光らせるためのモジュール
import random # くじ引きのようにランダムな数を出すためのモジュール
import time # 時間を計る（待機する）ためのモジュール

# LEDをPWMで使えるように準備する
# LED_PINS という変数（バケツ）に、使うピンを入れておく
LED_PINS = [board.GP2, board.GP3, board.GP4]
leds = []
for pin in LED_PINS:
    led = pwmio.PWMOut(pin, frequency=1000, duty_cycle=0)
    leds.append(led)

# PWMの最大値（いちばん明るい状態）
BRIGHTEST = 65535


# 花火を1発打ち上げる
def firework():
    # どのLEDが打ち上がるか、くじ引きで決める
    led = random.choice(leds)
    # パッと強く光る（明るさも毎回ちがう）
    led.duty_cycle = random.randint(30000, BRIGHTEST)
    # 今の明るさを変数（バケツ）に入れて、少しずつ小さくしていく
    brightness = led.duty_cycle
    while brightness > 200:
        brightness = int(brightness * 0.75)
        led.duty_cycle = brightness
        time.sleep(0.05)
    # 最後はきちんと消す
    led.duty_cycle = 0


# 大きな花火：3つ全部がいっしょに開く
def big_firework():
    for led in leds:
        led.duty_cycle = BRIGHTEST
    brightness = BRIGHTEST
    while brightness > 200:
        brightness = int(brightness * 0.8)
        for led in leds:
            led.duty_cycle = brightness
        time.sleep(0.06)
    for led in leds:
        led.duty_cycle = 0


while True:
    # 5回に1回くらい、大きな花火にする
    if random.randint(1, 5) == 1:
        big_firework()
    else:
        firework()
    # 次の打ち上げまでの待ち時間もランダムに
    time.sleep(0.1 + random.random() * 0.6)
