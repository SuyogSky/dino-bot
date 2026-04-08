# check_boxes.py
import mss
import numpy as np
from PIL import Image, ImageDraw

GAME_REGION = {'left': 636, 'top': 210, 'width': 616, 'height': 123}
CACTUS_DETECTION_BOX = [133, 83, 29, 37]
BIRD_DETECTION_BOX = [133, 43, 29, 37]


print("Taking a screenshot to check detection boxes...")

with mss.mss() as sct:
    # Get a screenshot of the game region
    img = sct.grab(GAME_REGION)
    
    # Convert to a PIL Image for drawing
    pil_img = Image.frombytes("RGB", img.size, img.bgra, "raw", "BGRX")
    
    # Get a drawing context
    draw = ImageDraw.Draw(pil_img)
    
    # Draw the cactus box (in red)
    # The coordinates are [x, y, width, height]
    x, y, w, h = CACTUS_DETECTION_BOX
    draw.rectangle([x, y, x + w, y + h], outline="red", width=2)
    
    # Draw the bird box (in blue)
    x, y, w, h = BIRD_DETECTION_BOX
    draw.rectangle([x, y, x + w, y + h], outline="blue", width=2)
    
    # Save the file
    output_filename = "debug_screenshot.png"
    pil_img.save(output_filename)
    
    print(f"Done! Check the image '{output_filename}' to see where the bot is looking.")
    # Optional: Open the image automatically
    try:
        pil_img.show()
    except Exception:
        pass