import board
import digitalio
import time

# --- LEDの設定 (GP25: オンボードLED) ---
led = digitalio.DigitalInOut(board.GP25)
led.direction = digitalio.Direction.OUTPUT

# --- タクトスイッチの設定 (GP16) ---
# 【重要】あえてプルアップもプルダウンもしない「フロート状態」
switch = digitalio.DigitalInOut(board.GP16)
switch.direction = digitalio.Direction.INPUT

print("========================================")
print("   FLOAT STATE CHAOS MONITOR (REPL)    ")
print("========================================")
print("Condition: No Pull-up / No Pull-down")
print("Status: LED will flash with noise...")
print("----------------------------------------")

# 前回の状態を保持
last_state = switch.value

# 変化した回数をカウント
change_count = 0

while True:
    current_state = switch.value

    # 状態が変化したときだけ処理を行う
    if current_state != last_state:
        change_count += 1
        
        # 状態を判定
        # switch.value が False (LOW) のとき、スイッチは押されている（またはGNDに繋がっている）
        # なので、LEDを点灯(True)させるために 'not' を使って反転させます
        led.value = not current_state
        
        # 状態を文字列にする
        state_str = "HIGH" if current_state else "LOW"
        
        # REPLに表示
        print(f"[CHANGE] State: {state_str} | Total Changes: {change_count}")
        
        # 状態を更新
        last_state = current_state

    # 非常に短い待機（REPLのバッファ溢れ防止）
    time.sleep(0.001)
