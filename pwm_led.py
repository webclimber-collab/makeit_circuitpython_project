#######################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
# file name: pwm_led.py
# This program makes an LED fade in and out using PWM.
#
# --- Modules (Tools) ---
import board  # マイコンのピンを扱うための道具
import pwmio  # 明るさを変えるための道具
import time   # 時間を計るための道具

# --- Setup ---
# LEDをつなぐピン（ここではGP2とします）
led_pin = board.GP2

# PWMの設定（明るさを細かく変えるための準備）
led = pwmio.PWMOut(led_pin, frequency=5000, duty_cycle=0)

# 明るさを変えるスピード
speed = 0.01

# --- Main Loop ---
while True:
    # だんだん明るくしていくよ
    for brightness in range(0, 6535):
        # 明るさを設定する
        led.duty_cycle = brightness
        # 少しだけ待つ
        time.sleep(speed)

    # だんだん暗くしていくよ
    for brightness in range(6535, 0, -1):
        # 明るさを設定する
        led.duty_cycle = brightness
        # 少しだけ待つ
        time.sleep(speed)