import subprocess
script = """
tell application "System Events"
    tell process "Keynote"
        -- assuming format inspector is open
        -- let's just print the UI elements
        return UI elements of window 1
    end tell
end tell
"""
res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
print(res.stdout)
