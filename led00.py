###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# file name: jingle.py
# [LEDをジングルベールのリズムで点灯する]
# 対象ボード: Raspberry Pi Pico / Pico 2
# LEDをリズムに乗せて光らせるプログラム
###########################################################

# --- 今回使うモジュール（道具）たち ---
import board          # 基板（ボード）のピンを操作するための道具
import digitalio      # デジタル入出力（LEDなど）を扱うための道具
import time           # 時間を計る（待機する）ための道具

# --- LEDの設定 ---
# GP2ピンをledという名前をつけて操作できるようにします
led = digitalio.DigitalInOut(board.GP2)
# ピンを「出力（外に出す）」方向に設定します
led.direction = digitalio.Direction.OUTPUT

# --- メインの動き（ループ） ---
# ずっと繰り返すメインの処理です
while True:
    # LEDを点灯させます
    led.value = True #ledを点灯
    time.sleep(1) # 1秒間待ちます
    led.value = False #ledを消灯
    time.sleep(1) # 1秒間待ちます
h*70    
