# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT

# ===========================================================================
# LEDの点滅
# ---------------------------------------------------------------------------
# このプログラムは、digitalio を使ったLEDの操作を
# 学ぶためのサンプルプログラムです。
# ---------------------------------------------------------------------------
# ===========================================================================

import board          # 基板（ボード）のピンを操作するためのライブラリ
import digitalio      # デジタル入出力（スイッチやLEDなど）を扱うためのライブラリ
import time           # 時間を計る（待機する）ためのライブラリ

# --- LEDの設定 ---
led = digitalio.DigitalInOut(board.GP2)  # GP2ピンを操作できるようにする
led.direction = digitalio.Direction.OUTPUT  # 出力（LEDを光らせる側）として設定

# --- メインの動き（ループ） ---
while True:
    led.value = 1        # LEDを点灯させる（1 = ON）
    time.sleep(0.4)      # 0.4秒待つ
    
    led.value = 0        # LEDを消灯させる（0 = OFF）
    time.sleep(0.05)     # 0.05秒（一瞬だけ）待つ
    
    led.value = 1        # もう一度点灯させる
    time.sleep(0.4)
    
    led.value = 0        # また一瞬だけ消す
    time.sleep(0.05)
    
    led.value = 1        # 三度目の点灯（少し長めに光らせる）
    time.sleep(0.85)
    
    led.value = 0        # 最後に消す
    time.sleep(0.05)
