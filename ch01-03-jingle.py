###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch01-03-jingle.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: ジングルベルのリズムでLEDを光らせます
###########################################################


# --- 今回使用するモジュール（道具） ---
import board          # 基板（ボード）のピンを操作するためのモジュール
import digitalio      # デジタル入出力（LEDなど）をあつかうためのモジュール
import time           # 時間を計る（待機する）ためのモジュール


# --- LEDの設定 ---
led = digitalio.DigitalInOut(board.GP2) # GP2ピンをledという名前をつけて操作できるようにします
led.direction = digitalio.Direction.OUTPUT # ピンを「OUTPUT（出力）」方向に設定します


# --- メロディのspeed（間隔） ---
speed = 0.4


# --- メインの動き（ループ） ---
while True:
    # ジングルベルのリズムでLEDを点灯させます
    led.value = True # ledを点灯
    time.sleep(speed) # speed秒間待ちます
    led.value = False # ledを消灯
    time.sleep(speed/5) # speed/5秒間待ちます


    led.value = True # ledを点灯
    time.sleep(speed) # speed秒間待ちます
    led.value = False # ledを消灯
    time.sleep(speed/5) # speed/5秒間待ちます


    led.value = True # ledを点灯
    time.sleep(speed*2) # speed*2秒間待ちます
    led.value = False # ledを消灯
    time.sleep(speed/5*2) # speed/5*2秒間待ちます
