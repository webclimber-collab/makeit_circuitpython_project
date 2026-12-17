###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch01-02-led01.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: 点灯時間がだんだん長くなるプログラム
###########################################################

#今回使うモジュール（道具）たち
import board #GPIOを使うためのモジュール
import digitalio #デジタルな入出力を使うためのモジュール
import time #時間を使うためのモジュール

#ledを使えるようにする
led = digitalio.DigitalInOut(board.GP2) # GPIO2番ピンをledとして使う
led.direction = digitalio.Direction.OUTPUT # ledを出力モードに設定

#ontimeの初期値を設定
on_time = 1.0    # ついている時間

#メインループ（ずっと繰り返す処理）
while True:
    led.value = True # LEDを点灯
    time.sleep(on_time) # on_timeの時間だけ待機
    led.value = False # LEDを消灯
    time.sleep(0.2) # 0.2秒だけ待機
    led.value = True
    time.sleep(on_time*2) #on_timeの2倍の時間だけ待機
    led.value = False
    time.sleep(0.2)
    led.value = True
    time.sleep(on_time*3) #on_timeの3倍の時間待機
    led.value = False
    time.sleep(0.2)
