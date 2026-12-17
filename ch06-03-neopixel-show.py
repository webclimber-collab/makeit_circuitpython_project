###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: ch06-03-neopixel-show.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: ボタンでアニメーションと色を切り替える光のショーです
###########################################################

# 今回使用するモジュール（道具）
import board      # ピンの名前が入っているモジュール（道具）
import digitalio  # ピンを入力・出力に使うモジュール（道具）
import neopixel   # NeoPixel を使うためのモジュール（道具）
import time       # 待つためのモジュール（道具）
from adafruit_led_animation.animation.chase import Chase
from adafruit_led_animation.animation.comet import Comet
from adafruit_led_animation.animation.pulse import Pulse
from adafruit_led_animation.animation.sparkle import Sparkle
from adafruit_led_animation.sequence import AnimationSequence
from adafruit_led_animation import color

# NeoPixel 20灯の棚を用意する（データ線は GP2）
pixels = neopixel.NeoPixel(board.GP2, 20, brightness=0.2, auto_write=False)

# アニメーションを4つ作って、棚に並べる
chase = Chase(pixels, speed=0.1, color=color.AMBER, size=4, spacing=4)
comet = Comet(pixels, speed=0.05, color=color.PURPLE, tail_length=8, bounce=True)
sparkle = Sparkle(pixels, speed=0.05, color=color.GOLD, num_sparkles=6)
pulse = Pulse(pixels, speed=0.1, color=color.TEAL, period=3)
animations = AnimationSequence(chase, comet, sparkle, pulse)

# ボタン1（GP16）とボタン2（GP17）の設定
button1 = digitalio.DigitalInOut(board.GP16)
button1.direction = digitalio.Direction.INPUT
button1.pull = digitalio.Pull.UP

button2 = digitalio.DigitalInOut(board.GP17)
button2.direction = digitalio.Direction.INPUT
button2.pull = digitalio.Pull.UP

# 色の棚と、今の色の番号を数える変数（バケツ）
colors = [color.AMBER, color.PURPLE, color.GOLD, color.TEAL, color.CYAN, color.PINK]
color_number = 0

# 前の値を覚えておく変数（バケツ）
last_state1 = button1.value
last_state2 = button2.value

while True:
    animations.animate()

    # ボタン1：アニメーションを切り替える
    current_state1 = button1.value
    if current_state1 != last_state1:
        if not current_state1:
            animations.next()
            pixels.fill(color.BLACK)  # 前のアニメーションの残りを消す
            time.sleep(0.5)  # チャタリング対策
        last_state1 = current_state1

    # ボタン2：今のアニメーションの色を変える
    current_state2 = button2.value
    if current_state2 != last_state2:
        if not current_state2:
            color_number = color_number + 1
            if color_number > 5:
                color_number = 0
            animations.current_animation.color = colors[color_number]
            time.sleep(0.5)  # チャタリング対策
        last_state2 = current_state2

    time.sleep(0.01)
