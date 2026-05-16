from mcp.server.fastmcp import FastMCP
from tools.keynote_tools import (
    open_keynote,
    create_blank_slide as create_blank_slide_func,
    add_shape,
    change_shape_color,
    add_text,
    show_slide_canvas as do_show_slide_canvas
)

mcp = FastMCP("KeynoteAutomation")

@mcp.tool()
def open_keynote_app():
    """Open Apple Keynote"""
    return open_keynote()

@mcp.tool()
def create_blank_slide():
    """Create a new blank slide"""
    return create_blank_slide_func()

@mcp.tool()
def draw_shape(shape_name: str, color: str):
    """Add a shape (rectangle, circle, etc) to the slide and fill it with color"""
    return add_shape(shape_name, color)

@mcp.tool()
def modify_shape_color(color: str):
    """Change the color of the currently selected shape"""
    return change_shape_color(color)

@mcp.tool()
def write_text(text: str):
    """Add text inside rectangle"""
    return add_text(text)

@mcp.tool()
def show_slide_canvas():
    """Ensure Keynote slide editing canvas is visible"""
    return do_show_slide_canvas()

if __name__ == "__main__":
    mcp.run()
