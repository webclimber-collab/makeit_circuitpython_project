###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch03-03-led-step-by-step.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: LEDをふわーっと消すプログラムです
###########################################################

# 今回使うモジュール（道具）はこちら
import board  # マイコンのピンを扱うための道具
import pwmio  # 明るさを変えるための道具
import time   # 時間を計るための道具

# PWMの設定（明るさを細かく変えるための準備）

led = pwmio.PWMOut(board.GP2, frequency=1000, duty_cycle=0) #ledという名前でGP2を設定
BRIGHTEST = 65535
led.duty_cycle = BRIGHTEST   # まず、いちばん明るく光らせる
brightness = BRIGHTEST

while brightness > 200:
    brightness = int(brightness * 0.8)   # 0.8倍ずつ小さくする
    led.duty_cycle = brightness
    print(brightness)                     # 今の明るさをコンソールに表示する
    time.sleep(0.06)                      # 0.06秒待つ

led.duty_cycle = 0   # 最後は消す
