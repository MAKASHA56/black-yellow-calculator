from PIL import Image, ImageDraw, ImageFont

def create_icon(size, filename):
    # Create a black background
    img = Image.new('RGB', (size, size), color='#000000')
    draw = ImageDraw.Draw(img)
    
    # Draw a yellow border
    border_width = size // 20
    draw.rectangle([0, 0, size, size], outline='#FFD700', width=border_width)
    
    # Draw a yellow calculator-like symbol (a simple grid)
    padding = size // 4
    draw.rectangle([padding, padding, size-padding, size-padding], outline='#FFD700', width=border_width)
    draw.line([padding, size//2, size-padding, size//2], fill='#FFD700', width=border_width)
    draw.line([size//2, padding, size//2, size-padding], fill='#FFD700', width=border_width)
    
    img.save(filename)

create_icon(192, 'icon-192.png')
create_icon(512, 'icon-512.png')
print("Icons generated successfully.")
