###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch02-07-power-meter.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: 充電メーターのようにLEDが満ちていき、満タンでお祝いし、減って力尽きるプログラムです。
###########################################################

# --- 今回使うモジュール（道具）たち ---
import board
import digitalio
import time

# --- LEDを設定します ---
led_pins = [board.GP2, board.GP3, board.GP4]

leds = []

for pin in led_pins:
    led = digitalio.DigitalInOut(pin)
    led.direction = digitalio.Direction.OUTPUT
    leds.append(led)

# --- チャージ：次のLEDがチカチカしてから点灯します ---
charge = [
    [1, 0, 0], [0, 0, 0], [1, 0, 0],
    [1, 1, 0], [1, 0, 0], [1, 1, 0],
    [1, 1, 1], [1, 1, 0], [1, 1, 1],
]

for frame in charge:
    for i in range(3):
        leds[i].value = frame[i]
    time.sleep(0.25)

# --- 満タン！：フラッシュとウェーブでお祝いします ---
full = [
    [1, 1, 1], [0, 0, 0], [1, 1, 1], [0, 0, 0],
    [1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 1, 0],
    [1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 1, 0],
    [1, 1, 1], [1, 1, 1],
]

for frame in full:
    for i in range(3):
        leds[i].value = frame[i]
    time.sleep(0.15)

# 満タンのまま、しばらくキープします
time.sleep(1)

# --- 放電：チャージよりゆっくり減っていきます ---
drain = [
    [1, 1, 0],
    [1, 0, 0],
]

for frame in drain:
    for i in range(3):
        leds[i].value = frame[i]
    time.sleep(0.7)

# --- ショボーン：最後の1個が力尽きます ---
sad = [
    [0, 0, 0], [1, 0, 0], [0, 0, 0],
    [0, 0, 0], [0, 0, 0],
    [1, 0, 0],
    [0, 0, 0],
]

for frame in sad:
    for i in range(3):
        leds[i].value = frame[i]
    time.sleep(0.4)
