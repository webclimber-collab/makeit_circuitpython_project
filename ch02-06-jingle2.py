###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch02-06-jingle2.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: ジングルベルのリズムでLEDを点灯させます
###########################################################

#今回使うモジュール
import board
import digitalio
import time

# --- LEDを設定します ---
led1 = digitalio.DigitalInOut(board.GP2)
led1.direction = digitalio.Direction.OUTPUT

led2 = digitalio.DigitalInOut(board.GP3)
led2.direction = digitalio.Direction.OUTPUT

led3 = digitalio.DigitalInOut(board.GP4)
led3.direction = digitalio.Direction.OUTPUT

# 3つのLEDをリスト（番号のついた棚）にまとめます
leds = [led1, led2, led3]

speed = 0.4
jingle = [1,1,2,1,1,2,1,1,1,1,4]

# --- カウントダウン ---

# 3つのLEDを全部点灯させます
for led in leds:
    led.value = True

# speed秒待ってから1つ消す、を繰り返します
for led in leds:
    time.sleep(speed)
    led.value = False
time.sleep(speed)
while True:
    for t in jingle:
        for led in leds:
            led.value = True
        time.sleep(speed * t)
        for led in leds:
            led.value = False
        time.sleep(speed * t / 5)
