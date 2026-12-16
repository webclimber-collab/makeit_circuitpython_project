import board
import digitalio
import time

# LEDの設定 (GP25)
led = digitalio.DigitalInOut(board.GP25)
led.direction = digitalio.Direction.OUTPUT

# タクトスイッチの設定 (GP16)
# 【重要】pull引数を指定しないことで、プルアップもプルダウンもしない「フロート状態」にします
switch = digitalio.DigitalInOut(board.GP16, pull=None)
switch.direction = digitalio.Direction.INPUT

print("--- フロート状態の確認テストを開始します ---")
print("スイッチを押すとLEDが点灯します。")
print("スイッチを押していない時、LEDが不規則に点滅（チャタリング）したら、それがフロート状態です。")

while True:
    # スイッチの状態を読み取る
    # スイッチを押すとGP16はGND(False)に繋がるので、not を使って判定します
    if not switch.value:
        # スイッチが押されているとき
        led.value = True
    else:
        # スイッチが押されていないとき
        led.value = False
    
    # 動作を少しだけ速めて、不安定な挙動を見やすくする
    time.sleep(0.01)
