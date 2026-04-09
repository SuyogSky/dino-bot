import time
import numpy as np
import pyautogui
import mss
import keyboard

# --- CONFIGURATION ---
# Replace these coordinates with the ones you found using find_coords.py

# 1. The bounding box for the entire game area on your screen
#    (top-left X, top-left Y, width, height)
GAME_REGION = {'left': 645, 'top': 187, 'width': 615, 'height': 95}
CACTUS_DETECTION_BOX = [115, 61, 40, 28]
BIRD_DETECTION_BOX = [115, 21, 40, 28]

# Hold longer when there are close or multiple cactus obstacles.
SHORT_JUMP_HOLD = 0.08
LONG_JUMP_HOLD = 0.14
FAST_JUMP_HOLD = 0.05
LAND_FAST_HOLD = 0.06
FAST_NEXT_JUMP_WINDOW = 0.35

# --- Bot Logic ---

def main():
    """The main bot logic loop."""
    print("Dino Bot starting in 3 seconds...")
    print("Press 'Q' at any time to quit.")
    time.sleep(3)

    is_night_mode = False
    last_check_time = time.time()
    prev_obstacle_present = False
    last_obstacle_pass_time = 0.0

    with mss.mss() as sct:
        while True:
            # Check for quit command
            if keyboard.is_pressed('q'):
                print("Quitting...")
                break

            # Capture the game screen
            img = sct.grab(GAME_REGION)
            img_np = np.array(img)

            # Periodically check for night mode
            current_time = time.time()
            if current_time - last_check_time > 1:
                bg_color_check = img_np[1, 1]  # Check a pixel at the top-left
                if bg_color_check[0] < 100:
                    is_night_mode = True
                else:
                    is_night_mode = False
                last_check_time = current_time

            # Define colors based on the mode
            if is_night_mode:
                # In night mode, obstacles are light, background is dark
                obstacle_color_threshold = 200
                is_obstacle = lambda pixel: pixel[0] > obstacle_color_threshold
            else:
                # In day mode, obstacles are dark, background is light
                obstacle_color_threshold = 100
                is_obstacle = lambda pixel: pixel[0] < obstacle_color_threshold

            # Get pixels from the detection boxes
            x, y, w, h = CACTUS_DETECTION_BOX
            cactus_roi = img_np[y:y+h, x:x+w]

            x, y, w, h = BIRD_DETECTION_BOX
            bird_roi = img_np[y:y+h, x:x+w]

            # Check for obstacles
            found_cactus = False
            for r in range(cactus_roi.shape[0]):
                for c in range(cactus_roi.shape[1]):
                    if is_obstacle(cactus_roi[r, c]):
                        found_cactus = True
                        break
                if found_cactus:
                    break

            found_bird = False
            for r in range(bird_roi.shape[0]):
                for c in range(bird_roi.shape[1]):
                    if is_obstacle(bird_roi[r, c]):
                        found_bird = True
                        break
                if found_bird:
                    break

            obstacle_present = found_cactus or found_bird
            if prev_obstacle_present and not obstacle_present:
                # The dino just passed an obstacle; land faster by ducking briefly.
                pyautogui.keyDown('down')
                time.sleep(LAND_FAST_HOLD)
                pyautogui.keyUp('down')
                last_obstacle_pass_time = current_time

            # Take action if an obstacle is found
            if found_bird:
                pyautogui.keyDown('down')
                time.sleep(0.25)  # Duck for a bit
                pyautogui.keyUp('down')
            elif found_cactus:
                jump_hold = FAST_JUMP_HOLD if 0 < current_time - last_obstacle_pass_time < FAST_NEXT_JUMP_WINDOW else SHORT_JUMP_HOLD
                pyautogui.keyDown('space')
                time.sleep(jump_hold)
                pyautogui.keyUp('space')

            prev_obstacle_present = obstacle_present
            # Small delay to prevent CPU overload
            time.sleep(0.005)

if __name__ == "__main__":
    main()