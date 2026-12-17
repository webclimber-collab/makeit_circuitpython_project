##########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch02-05-3led-pattern.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: 指定した順番でLEDを光らせるプログラムです
###########################################################

# --- 今回使うモジュール（道具）たち ---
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

speed = 1.0 #点灯時間を設定
#  LEDが光る順番を決めるリスト（0番、1番、2番、1番の順）
pattern = [0, 1, 2, 1]


# --- メインループ ---
while True :
    # patternリストに書かれた順番通りに、LEDを光らせます
    for num in pattern: # リストの「num番目」のLEDを、電気ON（True）にします
        leds[num].value = True
        time.sleep(speed) #speed秒だけ待機
        leds[num].value  = False # リストの「num番目」のLEDを、電気OFF（False）にします
