import board
import digitalio
import time

# タクトスイッチの設定 (GP16)
# 【重要】あえてプルアップもプルダウンもしない
switch = digitalio.DigitalInOut(board.GP16)
switch.direction = digitalio.Direction.INPUT

print("========================================")
print("   FLOAT STATE CHAOS MONITOR (REPL)    ")
print("========================================")
print("Condition: No Pull-up / No Pull-down")
print("Status: Looking for noise-induced changes...")
print("----------------------------------------")

# 前回の状態を保持
last_state = switch.value

# 変化した回数をカウントする（どれだけ暴れているか可視化するため）
change_count = 0

while True:
    current_state = switch.value

    # 状態が変化したときだけ表示
    if current_state != last_state:
        change_count += 1
        
        # 状態を分かりやすく表示
        # True = HIGH (電圧が高い), False = LOW (電圧が低い)
        state_str = "HIGH" if current_state else "LOW"
        print(f"[CHANGE] State: {state_str} | Total Changes: {change_count}")
        
        last_state = current_state

    # 非常に短い待機（これを入れることでREPLの処理が追いつくようにします）
    # 0にすると速すぎてREPLが固まることがあるので、最小限の待機を入れます
    time.sleep(0.001)
