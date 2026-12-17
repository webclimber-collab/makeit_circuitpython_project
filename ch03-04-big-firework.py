###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch03-04-big-firework.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: 3つのLEDをいっしょに光らせる大きな花火のプログラムです
###########################################################

# --- 今回使用するモジュール（道具） ---
import board # 基板（ボード）のピンを操作するためのモジュール
import pwmio # PWM（パルス幅変調）でLEDを光らせるためのモジュール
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


while True:
    # 3つ全部を一斉に最大まで光らせる
    for led in leds:
        led.duty_cycle = BRIGHTEST
    # 今の明るさを変数（バケツ）に入れて、少しずつ小さくしていく
    brightness = BRIGHTEST
    while brightness > 200:
        brightness = int(brightness * 0.8)
        for led in leds:
            led.duty_cycle = brightness
        # コンソールに今の明るさを表示する（数字が小さくなっていくのが見える）
        print(brightness)
        time.sleep(0.06)
    # 最後はきちんと消す
    for led in leds:
        led.duty_cycle = 0
    # 次の打ち上げまで少し休む
    time.sleep(0.5)
