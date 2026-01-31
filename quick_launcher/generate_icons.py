"""Generate tray icons for different states."""

from PIL import Image, ImageDraw

def create_icon(color, filename, size=64):
    """Create a simple circular icon with the given color.

    Args:
        color: RGB tuple or color name
        filename: Output filename
        size: Icon size in pixels
    """
    # Create image with transparent background
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Draw circle
    margin = 4
    draw.ellipse(
        [margin, margin, size - margin, size - margin],
        fill=color,
        outline=(255, 255, 255, 180),
        width=2
    )

    # Save
    img.save(filename, 'PNG')
    print(f"Created {filename}")


if __name__ == '__main__':
    import os

    # Get icons directory
    icons_dir = os.path.join(os.path.dirname(__file__), 'icons')
    os.makedirs(icons_dir, exist_ok=True)

    # Create icons for each state
    create_icon((128, 128, 128), os.path.join(icons_dir, 'icon-idle.png'))      # Gray
    create_icon((100, 180, 255), os.path.join(icons_dir, 'icon-1.png'))         # Light blue
    create_icon((255, 220, 100), os.path.join(icons_dir, 'icon-2.png'))         # Yellow
    create_icon((255, 160, 80), os.path.join(icons_dir, 'icon-3.png'))          # Orange
    create_icon((80, 220, 120), os.path.join(icons_dir, 'icon-ready.png'))      # Green

    print("\n✓ All icons generated successfully!")
