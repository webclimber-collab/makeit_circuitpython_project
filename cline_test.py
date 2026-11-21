import board
import digitalio
import time

# LEDを操作するための道具（モジュール）を用意します
led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

# LEDを1秒ごとに点滅させる処理
while True:
    # 点灯させて、1秒間待つ
    led.value = True()
    time.sleep(1)
    # 消灯させて、1秒間待つ
    led.value = False()
    time.sleep(1)
