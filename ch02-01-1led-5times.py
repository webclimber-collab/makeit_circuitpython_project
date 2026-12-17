###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch02-01-1led-5times.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: LEDを5回光らせるプログラムです。
###########################################################

# --- 今回使うモジュール（道具）たち ---
import board #gpioのピンを使うためのモジュールです
import digitalio #デジタル入出力を使うためのモジュールです
import time #時間を使うためのモジュールです

# --- LEDを設定します ---
led = digitalio.DigitalInOut(board.GP2) #ledという名前でGP2を使えるようにします
led.direction = digitalio.Direction.OUTPUT #ledの方向をアウトプット（出力）に設定します

wait_time=0.5 #LEDの点灯時間

# ---メイン処理---
for i in range(5): #for文を使って5回繰り返します
    led.value = True #LEDを点灯します
    time.sleep(wait_time) #wait_time秒待ちます
    led.value = False #LEDを消灯します
    time.sleep(wait_time) #wait_time秒待ちます
