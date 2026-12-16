###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: c2-3ledrythm.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: 3つのLEDを二つのパターンで点滅させます
###########################################################

# --- 今回使うモジュール(道具）たち ---
import board #gpioのピンを使うためのモジュールです
import digitalio #デジタル入出力を使うためのモジュールです
import time #時間を使うためのモジュールです

# --- LEDを設定します ---
led1 = digitalio.DigitalInOut(board.GP2) #led1という名前でGP2を使えるようにします
led1.direction = digitalio.Direction.OUTPUT #led1の方向をアウトプット（出力）に設定します
led2 = digitalio.DigitalInOut(board.GP3) #led2という名前でGP3を使えるようにします
led2.direction = digitalio.Direction.OUTPUT #led2の方向をアウトプット（出力）に設定します
led3 = digitalio.DigitalInOut(board.GP4) #led3という名前でGP4を使えるようにします
led3.direction = digitalio.Direction.OUTPUT #led3の方向をアウトプット（出力）に設定します

leds = [led1, led2, led3] #ledsという名前でled1,led2,led3をまとめます

wait_time=0.5 #LEDの点灯時間

# ---メインループ（繰り返し処理）---

while True: #while文を使って繰り返し処理を行います
    for led in leds: #for文を使ってledsの中のled1,led2,led3を順番に取り出します
        led.value = True #LEDを点灯します
        time.sleep(wait_time) #wait_time秒待ちます
        led.value = False #LEDを消灯します
        time.sleep(wait_time) #wait_time秒待ちます
    for i  in range(2): #for文を使って2回繰り返します
        for led in leds: #for文を使ってledsの中のled1,led2,led3を順番に取り出します
                led.value = True #LEDを点灯します
                time.sleep(wait_time/2) #wait_time/2秒待ちます
                led.value = False #LEDを消灯します
                time.sleep(wait_time/2) #wait_time/2秒待ちます
