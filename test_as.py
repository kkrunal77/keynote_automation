import subprocess
import time

subprocess.run(["open", "-a", "Keynote"])
time.sleep(2)
subprocess.run(["osascript", "-e", 'tell application "System Events" to keystroke "n" using command down'])
time.sleep(2)
subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 36']) # enter
time.sleep(2)

script = """
tell application "Keynote"
    tell front document
        tell current slide
            make new shape with properties {position:{200, 200}, width:300, height:300}
        end tell
    end tell
end tell
"""
res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
print("AS Output:", res.stdout)
print("AS Error:", res.stderr)
