###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch06-02-neopixel-animation.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: アニメーションを5秒ごとに切り替えます
###########################################################

# 今回使用するモジュール（道具）
import board      # ピンの名前が入っているモジュール（道具）
import neopixel   # NeoPixel を使うためのモジュール（道具）
from adafruit_led_animation.animation.chase import Chase
from adafruit_led_animation.animation.comet import Comet
from adafruit_led_animation.animation.pulse import Pulse
from adafruit_led_animation.animation.sparkle import Sparkle
from adafruit_led_animation.sequence import AnimationSequence
from adafruit_led_animation import color

# NeoPixel 20灯の棚を用意する（データ線は GP2）
pixels = neopixel.NeoPixel(board.GP2, 20, brightness=0.2, auto_write=False)

# アニメーションを4つ作る
chase = Chase(pixels, speed=0.1, color=color.AMBER, size=4, spacing=4)
comet = Comet(pixels, speed=0.05, color=color.PURPLE, tail_length=8, bounce=True)
sparkle = Sparkle(pixels, speed=0.05, color=color.GOLD, num_sparkles=6)
pulse = Pulse(pixels, speed=0.1, color=color.TEAL, period=3)

# 棚に並べて、5秒ごとに次へ進むようにする
animations = AnimationSequence(
    chase, comet, sparkle, pulse, advance_interval=5, auto_clear=True
)

while True:
    animations.animate()
