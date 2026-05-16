import subprocess
import pyautogui
import time

# ── Color map: float 0.0–1.0 for System Events color well ────────────────────
COLOR_MAP = {
    "red":     "FF0000",
    "green":   "00CC00",
    "blue":    "0000FF",
    "yellow":  "FFFF00",
    "orange":  "FFA500",
    "purple":  "800080",
    "pink":    "FF69B4",
    "white":   "FFFFFF",
    "black":   "000000",
    "cyan":    "00FFFF",
    "magenta": "FF00FF",
    "gray":    "808080",
}

# ── Helpers ───────────────────────────────────────────────────────────────────

def _run(script: str) -> tuple[int, str, str]:
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()

def _ensure_keynote_front():
    _run('tell application "Keynote" to activate')
    time.sleep(0.5)

def _apply_color(color: str):
    """
    Open the Color Fill panel by pressing the color well in the Format panel,
    then set the hex value directly.
    """
    hex_color = COLOR_MAP.get(color.lower(), "FF0000")
    if color.lower() not in COLOR_MAP:
        print(f"[color] Unknown '{color}', defaulting to red.")

    _ensure_keynote_front()

    # Press the Color Well to open the Colors panel
    _run("""
    tell application "System Events"
        tell process "Keynote"
            set w to window 1
            set allUI to entire contents of w
            repeat with e in allUI
                try
                    if role of e is "AXColorWell" then
                        perform action "AXPress" of e
                        exit repeat
                    end if
                end try
            end repeat
        end tell
    end tell
    """)
    time.sleep(1.0)

    # In the Colors panel, switch to Hex Sliders and input the hex value
    _run(f"""
    tell application "System Events"
        tell process "Keynote"
            set wName to "Color Fill"
            if exists window "Colors" then
                set wName to "Colors"
            end if
            
            if exists window wName then
                tell window wName
                    try
                        -- Switch to sliders (button 2 of toolbar)
                        click (button 2 of toolbar 1)
                        delay 0.5
                        -- Click popup to choose "Hex Color #"
                        click pop up button 1
                        delay 0.2
                        click menu item "Hex Color #" of menu 1 of pop up button 1
                    end try
                    delay 0.5
                    
                    -- Find the text field and set its value
                    set allUI to entire contents
                    repeat with e in allUI
                        try
                            if role of e is "AXTextField" then
                                set value of e to "{hex_color}"
                                keystroke return
                                exit repeat
                            end if
                        end try
                    end repeat
                    
                    -- Close the Color panel
                    delay 0.5
                    click button 1
                end tell
            end if
        end tell
    end tell
    """)
    time.sleep(0.5)


# ── Public tool functions ─────────────────────────────────────────────────────

def open_keynote():
    """Launch Keynote."""
    subprocess.run(["open", "-a", "Keynote"])
    time.sleep(4)
    return "Keynote opened"


def create_blank_slide():
    """Create a new blank Keynote presentation directly in the app."""
    # Make a new document and delete all default items
    rc, _, err = _run("""
    tell application "Keynote"
        activate
        if (count of documents) = 0 then
            make new document with properties {document theme: theme "White"}
            delay 1
        end if
        tell front document
            tell current slide
                delete every iWork item
            end tell
        end tell
    end tell
    """)
    time.sleep(1)

    if rc != 0:
        return f"Error creating blank slide: {err}"

    return "Blank slide created"


def add_shape(shape_name: str, color: str):
    """
    Insert a shape via the Insert > Shape menu, resize it, then colour it
    using the Format panel — entirely via UI, no files.
    """
    _ensure_keynote_front()
    shape_name_cap = shape_name.strip().capitalize()

    # Insert via Insert > Shape > <name>
    rc, _, err = _run(f"""
    tell application "System Events"
        tell process "Keynote"
            click menu item "{shape_name_cap}" of menu "Shape" of menu item "Shape" ¬
                of menu "Insert" of menu bar item "Insert" of menu bar 1
        end tell
    end tell
    """)
    time.sleep(1.2)

    if rc != 0:
        return f"Could not insert shape '{shape_name_cap}': {err}"

    # Resize via AppleScript (position/size properties ARE settable)
    _run("""
    tell application "Keynote"
        tell front document
            tell current slide
                set s to last shape
                set width of s to 500
                set height of s to 350
            end tell
        end tell
    end tell
    """)
    time.sleep(0.5)

    # Ensure format panel is open so color well exists
    _run("""
    tell application "System Events"
        tell process "Keynote"
            keystroke "i" using {command down, option down}
        end tell
    end tell
    """)
    time.sleep(0.5)

    # Set colour (the shape is still selected after insertion)
    _apply_color(color)

    return f"{shape_name_cap} added and made bigger"


def add_text(text: str):
    """
    Set text on the last shape via AppleScript (text IS settable).
    """
    rc, _, err = _run(f"""
    tell application "Keynote"
        tell front document
            tell current slide
                set object text of last shape to "{text}"
            end tell
        end tell
    end tell
    """)
    if rc != 0:
        return f"Error adding text: {err}"
    return f"Text added: {text}"


def change_shape_color(color: str):
    """
    Select the last shape then change its fill colour via the Format panel.
    """
    _ensure_keynote_front()

    # Use AppleScript to select the last shape
    _run("""
    tell application "Keynote"
        tell front document
            tell current slide
                if (count of shapes) > 0 then
                    -- AppleScript setting selection in Keynote is buggy, but we can try UI
                    -- Better yet, if it's the only shape, just press tab
                end if
            end tell
        end tell
    end tell
    """)
    
    # Click the slide canvas to ensure Keynote has focus, then select all
    # shapes on slide and deselect so only the click lands on the shape.
    # Safest: double-press Escape to deselect, then use Tab to select first shape.
    pyautogui.press("escape")
    time.sleep(0.2)
    pyautogui.press("escape")
    time.sleep(0.2)

    # Use Tab to select the first/only shape
    pyautogui.press("tab")
    time.sleep(0.4)

    # Ensure format panel is open so color well exists
    _run("""
    tell application "System Events"
        tell process "Keynote"
            keystroke "i" using {command down, option down}
        end tell
    end tell
    """)
    time.sleep(0.5)

    _apply_color(color)
    return f"Shape color changed to {color}"


def show_slide_canvas():
    """Bring Keynote to the foreground."""
    _ensure_keynote_front()
    return "Slide canvas visible"
