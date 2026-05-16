import subprocess
script = """
tell application "Keynote"
    tell front document
        tell current slide
            set theShape to last shape
            set background fill type of theShape to solid fill
            -- this might fail but let's see
            -- set color of theShape to {65535, 65535, 0}
        end tell
    end tell
end tell
"""
res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
print("Out:", res.stdout)
print("Err:", res.stderr)
