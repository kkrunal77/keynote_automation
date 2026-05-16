import subprocess
script = """
tell application "Keynote"
    tell front document
        tell current slide
            set theShape to last shape
            set width of theShape to 500
            set height of theShape to 400
            set object text of theShape to "AppleScript Text Works!"
        end tell
    end tell
end tell
"""
res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
print("Out:", res.stdout)
print("Err:", res.stderr)
