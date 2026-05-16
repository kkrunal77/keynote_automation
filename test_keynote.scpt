tell application "Keynote"
    activate
    tell front document
        tell current slide
            set theShape to make new shape with properties {position:{100, 100}, width:200, height:200}
            -- try to set color
            -- set color of theShape to {65535, 0, 0}
        end tell
    end tell
end tell
