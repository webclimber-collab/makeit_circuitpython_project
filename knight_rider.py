###########################################################
# SPDX-FileCopyrightText: 2026 webclimbers
# SPDX-License-Identifier: MIT
###########################################################
# ファイル名: knight_rider.py
# 対象ボード: Raspberry Pi Pico / Pico 2
# このプログラムは: Neopixelでナイトライダー風のイルミネーションを実現します
###########################################################

# --- 今回使うモジュールたち ---
import time
import board
import neopixel
from adafruit_led_animation.animation.comet import Comet # Cometの名前でインポート
from adafruit_led_animation.animation.chase import Chase # Chaseの名前でインポート
from adafruit_led_animation.animation.rainbowsparkle import RainbowSparkle # RainbowSparkleをインポート
from adafruit_led_animation.sequence import AnimationSequence # AnimationSequenceはanimationsの順番を決めるために使います

#colorは色を指定するためのものです。color.REDのように指定します.
#使用できる色はRED,YELLOW,ORANGE,GREEN,TEAL,CYAN,BLUE,PURPLE,MAGENTA,WHITE,BLACK,GOLD,PINK,AQUA,JADE,AMBER,OLD_LACE
from adafruit_led_animation import color 

# --- Neopixelの設定 ---
num_pixels = 10

pixels = neopixel.NeoPixel(board.GP28, num_pixels) # NeopixelはGP28に設定
pixels.brightness = 0.3 # 明るさを30%に設定

comet = Comet(pixels, speed=0.1, color=color.GREEN, tail_length=10, bounce=True) #cometの名前で各種設定を行います。bounce=Trueは端まで行ったら反対方向に戻る設定です。
comet1= Comet(pixels, speed=0.05, color=color.ORANGE, tail_length=5, bounce=True) #tail_lengthは光の尾の長さを指定します。
chase = Chase(pixels, speed=0.1, size=4, spacing=6, color=color.AMBER) #chaseの名前で各種設定を行います。sizeは光るLEDの数、spacingは光るLEDの間隔を指定します。
chase1 = Chase(pixels, speed=0.05, size=3, spacing=6, color=color.PURPLE) #chase1の名前で各種設定を行います。colorはPURPLE
rainbow_sparkle = RainbowSparkle(pixels, speed=1, num_sparkles=1) #rainbow_sparkleの名前で各種設定を行います。num_sparklesは光るLEDの数を指定します。
# animationsの名前で各種設定を行います。
# comet,comet1,chase,chase1,rainbow_sparkleの順番で表示されます。advance_intervalは次のアニメーションに切り替わるまでの時間を指定します。
animations = AnimationSequence(comet, comet1, chase, chase1,rainbow_sparkle, advance_interval=5, auto_clear=True) 


while True:
    animations.animate() # animationsを実行します。