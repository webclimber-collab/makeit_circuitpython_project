###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch03-02-pwm.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: PWMを使って光の強さを65536段階に調整します
###########################################################

# 今回使うモジュール（道具）はこちら
import board  # マイコンのピンを扱うための道具
import pwmio  # 明るさを変えるための道具
import time   # 時間を計るための道具

# PWMの設定（明るさを細かく変えるための準備）

led = pwmio.PWMOut(board.GP2, frequency=1000, duty_cycle=0) #ledという名前でGP2を設定

while True:
    led.duty_cycle = 65535   # まぶしく
    time.sleep(1)
    led.duty_cycle = 32768   # 明るく
    time.sleep(1)
    led.duty_cycle = 0       # 消す
    time.sleep(1)
