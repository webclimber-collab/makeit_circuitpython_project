###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: fake_pwm.py
# このプログラムは: PWMを擬似的に体験するためのものです
# 対象ボード: Raspberry Pi Pico / Pico 2
###########################################################

#今回使うモジュール（道具）たち
import board #GPIOを使うためのモジュール
import digitalio #デジタルな入出力を使うためのモジュール
import time #時間を使うためのモジュール

#ledを使えるようにする
led = digitalio.DigitalInOut(board.GP2) # GPIO2番ピンをledとして使う
led.direction = digitalio.Direction.OUTPUT # ledを出力モードに設定

# --- 【ミッション】ここを 0〜100 の数字に変えてみよう！ ---
brightness = 50  # 50% の明るさ
# -------------------------------------------------------

# 点滅のスピード（1周期の時間）。ここを変えると明るさの変化の「速さ」が変わるよ。
# 0.01秒（10ms）くらいが、ちょうど「点滅が見えなくなる」魔法の速さ！
total_time = 0.01 

while True:
    # 「明るさ(%)」から「光る時間」を計算するよ
    on_time = total_time * (brightness / 100)
    off_time = total_time - on_time

    led.value = True
    time.sleep(on_time)
    led.value = False
    time.sleep(off_time)
