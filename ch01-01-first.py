###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch01-01-first.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: LEDを点滅させるプログラムです。
###########################################################


# --- 今回使うモジュール（道具）たち ---
import board          # 基板（ボード）のピンを操作するためのモジュール
import digitalio      # デジタル入出力（LEDなど）をあつかうためのモジュール
import time           # 時間を計る（待機する）ためのモジュール


# --- LEDの設定 ---
led = digitalio.DigitalInOut(board.GP2)  # GP2ピンを操作できるようにしてledという名前をつけます
led.direction = digitalio.Direction.OUTPUT  # ピンをOUTPUT（出力）として設定します


# --- メインの動き（ループ） ---
while True:
    led.value = True  # LEDを点灯させます
    time.sleep(1)     # 1秒間待ちます
    led.value = False # LEDを消灯させます
    time.sleep(1)     # 1秒間待ちます
