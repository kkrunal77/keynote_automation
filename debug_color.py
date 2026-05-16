import pyautogui
import subprocess
import time

# Step 1: make sure Keynote is in front
subprocess.run(["osascript", "-e", 'tell application "Keynote" to activate'], stdout=subprocess.DEVNULL)
time.sleep(1)

# Step 2: Open/toggle Format panel (Cmd+Option+I)
pyautogui.hotkey("command", "option", "i")
time.sleep(1.5)

# Step 3: Report screen size
w, h = pyautogui.size()
print(f"Screen size: {w} x {h}")

# Step 4: Take a screenshot and save it
screenshot = pyautogui.screenshot()
path = "debug_screenshot.png"
screenshot.save(path)
print(f"Screenshot saved to: {path}")
print(f"Right-edge of screen is at x={w}. The format panel should appear near x={w - 250} to x={w}")
print("Open debug_screenshot.png and look for the color swatch/fill section,")
print("then note the exact (x, y) of the yellow and green color wells.")
