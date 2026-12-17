# make it プログラミング入門 サンプルプログラム集

[make it](https://makeit.webclimbers.info/)「プログラミング入門」第1章から第6章で使うプログラムを集めたものです。Raspberry Pi Pico / Pico 2 と CircuitPython で動かします。

## 使い方

動かしたいファイルを、Pico の `CIRCUITPY` ドライブに `code.py` という名前でコピーしてください。保存するとすぐに動き出します。

ファイル名は `ch章番号-章の中の順番-名前.py` の形です。たとえば `ch01-01-first.py` は第1章の1本目です。

配線や部品については、各章のページを見てください。

## プログラム一覧

### [第1章 LEDを光らせる](https://makeit.webclimbers.info/programming-intro/ch1/)

| ファイル | 内容 |
|---|---|
| ch01-01-first.py | LEDを点滅させるプログラムです。 |
| ch01-02-led01.py | 点灯時間がだんだん長くなるプログラム |
| ch01-03-jingle.py | ジングルベルのリズムでLEDを光らせます |

### [第2章 前編 forとリスト](https://makeit.webclimbers.info/programming-intro/ch2a/)／[後編 forとリストの総まとめ](https://makeit.webclimbers.info/programming-intro/ch2b/)

| ファイル | 内容 |
|---|---|
| ch02-01-1led-5times.py | LEDを5回光らせるプログラムです。 |
| ch02-02-3led.py | 3つのLEDを順番に光らせるプログラムです。 |
| ch02-03-rhythm3.py | 3つのLEDで3拍子のリズムを刻むプログラムです。 |
| ch02-04-count-down.py | 3つのLEDを全点灯させてから、1秒ごとに1つずつ消すプログラムです。 |
| ch02-05-3led-pattern.py | 指定した順番でLEDを光らせるプログラムです |
| ch02-06-jingle2.py | ジングルベルのリズムでLEDを点灯させます |
| ch02-07-power-meter.py | 充電メーターのようにLEDが満ちていき、満タンでお祝いし、減って力尽きるプログラムです。 |

### [第3章 LEDを自由に光らせましょう](https://makeit.webclimbers.info/programming-intro/ch3/)

| ファイル | 内容 |
|---|---|
| ch03-01-fake-pwm.py | PWMを擬似的に体験するためのものです |
| ch03-02-pwm.py | PWMを使って光の強さを65536段階に調整します |
| ch03-03-led-step-by-step.py | LEDをふわーっと消すプログラムです |
| ch03-04-big-firework.py | 3つのLEDをいっしょに光らせる大きな花火のプログラムです |

### [第4章 花火を打ち上げる](https://makeit.webclimbers.info/programming-intro/ch4/)

| ファイル | 内容 |
|---|---|
| ch04-01-firework.py | フワーッとランダムにLEDを光らせます |
| ch04-02-firework-def.py | firework.py を関数（レシピ）として使うサンプルです |
| ch04-03-fireworks.py | ランダムに花火を打ち上げるプログラムです |

### [第5章 スイッチでPico / Pico 2と話してみよう](https://makeit.webclimbers.info/programming-intro/ch5/)

| ファイル | 内容 |
|---|---|
| ch05-01-switch-monitor.py | スイッチの値がふらふらする様子を観察します |
| ch05-02-switch-count.py | スイッチを押すたびに、点くLEDの数を0→1→2→3→0 と切り替えます（家電ちっく） |

### 第6章 NeoPixelで光のショーを作ろう（準備中）

| ファイル | 内容 |
|---|---|
| ch06-01-neopixel-one.py | NeoPixel の1個目を赤く光らせて、1秒後に消します |
| ch06-02-neopixel-animation.py | アニメーションを5秒ごとに切り替えます |
| ch06-03-neopixel-show.py | ボタンでアニメーションと色を切り替える光のショーです |

## ライセンス

MIT ライセンスです。自由に使って、書き換えてかまいません。ただし、各ファイルの冒頭にある著作権表示（SPDX の行）は残してください。
