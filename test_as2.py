import subprocess
script = """
tell application "Keynote"
    tell front document
        tell current slide
            properties of first shape
        end tell
    end tell
end tell
"""
res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
print(res.stdout)
