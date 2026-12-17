###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch05-01-switch-monitor.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: スイッチの値がふらふらする様子を観察します
###########################################################


# --- 今回使用するモジュール（道具） ---
import board # 基板（ボード）のピンを操作するためのモジュール
import digitalio # ピンを入力・出力に使うためのモジュール
import time # 時間を計る（待機する）ためのモジュール

# --- 本体のLEDの設定 (GP25) ---
led = digitalio.DigitalInOut(board.GP25)
led.direction = digitalio.Direction.OUTPUT

# --- タクトスイッチの設定 (GP16) ---
# 【大事】あえてプルアップをしない「フロート状態」
switch = digitalio.DigitalInOut(board.GP16)
switch.direction = digitalio.Direction.INPUT

print("=== フロート状態モニター ===")
print("スイッチを押したり、離したりしてみよう")

# 前の値を覚えておく変数（バケツ）
last_state = switch.value

# 値がかわった回数を数える変数（バケツ）
change_count = 0

while True:
    # 今の値を読む
    current_state = switch.value

    # 前の値とちがうときだけ、中のことをする
    if current_state != last_state:
        change_count = change_count + 1

        # 押しているときは False (LOW) になるので、
        # not で反対にして、押したらLEDが点くようにする
        led.value = not current_state

        # True は HIGH、False は LOW と表示する
        if current_state:
            state_str = "HIGH"
        else:
            state_str = "LOW"

        print("かわった！", state_str, change_count, "回目")

        # 今の値を「前の値」として覚え直す
        last_state = current_state

    # 表示が多すぎないように、ほんの少しだけ待つ
    time.sleep(0.001)
