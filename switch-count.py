# ------------------------------------------------------------
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
# ------------------------------------------------------------
# ファイル名: switch-count.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: スイッチを押すたびに、点くLEDの数を
#   0→1→2→3→0 と切り替えます（家電ちっく）
# ------------------------------------------------------------

# 今回使用するモジュール（道具）
import board       # ピンの名前が入っているモジュール（道具）
import digitalio   # ピンを入力・出力に使うモジュール（道具）
import time        # 待つためのモジュール（道具）

# LED_PINS という定数（鍵をかけられる金庫）に、使うピンを入れておく
LED_PINS = [board.GP2, board.GP3, board.GP4]
leds = []
for pin in LED_PINS:
    led = digitalio.DigitalInOut(pin)
    led.direction = digitalio.Direction.OUTPUT
    leds.append(led)

# --- タクトスイッチの設定 (GP16) ---
switch = digitalio.DigitalInOut(board.GP16)
switch.direction = digitalio.Direction.INPUT
switch.pull = digitalio.Pull.UP

# 点ける数を数える変数（バケツ）。0は全消灯
count = 0
# 前の値を覚えておく変数（バケツ）
last_state = switch.value

while True:
    current_state = switch.value

    # 値がかわった瞬間を見つける
    if current_state != last_state:
        # 押した瞬間だけ、中のことをする
        if not current_state:
            # 数を1つ増やす。3の次は0（全消灯）に戻る
            count = count + 1
            if count > 3:
                count = 0

            # count個だけ点けて、残りは消す
            for i in range(3):
                if i < count:
                    leds[i].value = True
                else:
                    leds[i].value = False

            # チャタリング対策。跳ねが収まるまで少し待つ
            time.sleep(0.5)

        last_state = current_state

    time.sleep(0.01)