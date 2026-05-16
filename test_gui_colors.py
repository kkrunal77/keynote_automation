import subprocess
script = """
tell application "System Events"
    tell process "Keynote"
        set frontmost to true
        return name of every window
    end tell
end tell
"""
res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
print("Out:", res.stdout)
print("Err:", res.stderr)
