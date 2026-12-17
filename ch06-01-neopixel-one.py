###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch06-01-neopixel-one.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: NeoPixel の1個目を赤く光らせて、1秒後に消します
###########################################################

# 今回使用するモジュール（道具）
import board      # ピンの名前が入っているモジュール（道具）
import neopixel   # NeoPixel を使うためのモジュール（道具）
import time       # 待つためのモジュール（道具）

# NeoPixel 20灯の棚を用意する（データ線は GP2）
pixels = neopixel.NeoPixel(board.GP2, 20, brightness=0.2, auto_write=False)

pixels[0] = (255, 0, 0)      # 1個目に赤を入れる
pixels.show()                # 送って光らせる
time.sleep(1)                # 1秒待つ
pixels[0] = (0, 0, 0)        # 消す
pixels.show()
