# setup_bot.py
import pyautogui
import time

def get_coords_after_enter(prompt_message):
    """Waits for the user to press Enter, then gets the mouse coordinates."""
    input(prompt_message)
    position = pyautogui.position()
    print(f"OK! Recorded position: {position}\n")
    time.sleep(1)
    return position

def main():
    """A guided setup to get all the coordinates for the dino bot."""
    print("--- Dino Bot Coordinate Setup ---")
    print("We will now find the 4 critical points on your screen.")
    print("For each step, move your mouse to the correct location and then press Enter in this terminal.\n")

    # 1. Get the game's top-left corner
    game_top_left = get_coords_after_enter("STEP 1 of 4: Move your mouse to the TOP-LEFT corner of the game area, then press Enter...")

    # 2. Get the game's bottom-right corner
    game_bottom_right = get_coords_after_enter("STEP 2 of 4: Now, move your mouse to the BOTTOM-RIGHT corner of the game area, then press Enter...")

    # 3. Get the obstacle detection box top-left corner
    obstacle_box_top_left = get_coords_after_enter("STEP 3 of 4: Move your mouse to where the bot should START looking for obstacles (in front of the dino), then press Enter...")

    # 4. Get the obstacle detection box bottom-right corner
    obstacle_box_bottom_right = get_coords_after_enter("STEP 4 of 4: Finally, move your mouse to define the END of the detection box, then press Enter...")

    print("--- All coordinates recorded! ---")
    print("Calculating the final configuration...\n")

    # --- Do all the math automatically ---
    
    # Calculate GAME_REGION
    game_left = game_top_left.x
    game_top = game_top_left.y
    game_width = game_bottom_right.x - game_top_left.x
    game_height = game_bottom_right.y - game_top_left.y

    # Calculate CACTUS_DETECTION_BOX (relative coordinates)
    cactus_x_offset = obstacle_box_top_left.x - game_left
    cactus_y_offset = obstacle_box_top_left.y - game_top
    cactus_width = obstacle_box_bottom_right.x - obstacle_box_top_left.x
    cactus_height = obstacle_box_bottom_right.y - obstacle_box_top_left.y
    
    # Automatically estimate a good position for the BIRD_DETECTION_BOX
    # It will be the same width and x-position, but just a bit higher up.
    bird_x_offset = cactus_x_offset
    bird_y_offset = cactus_y_offset - 40 # Move 40 pixels up
    bird_width = cactus_width
    bird_height = cactus_height

    # --- Print the final, copy-and-pasteable code ---
    
    print("-----------------------------------------------------------------")
    print("COPY THE CODE BLOCK BELOW and paste it into your dino_bot.py file")
    print("-----------------------------------------------------------------\n")

    print(f"GAME_REGION = {{'left': {game_left}, 'top': {game_top}, 'width': {game_width}, 'height': {game_height}}}")
    print(f"CACTUS_DETECTION_BOX = [{cactus_x_offset}, {cactus_y_offset}, {cactus_width}, {cactus_height}]")
    print(f"BIRD_DETECTION_BOX = [{bird_x_offset}, {bird_y_offset}, {bird_width}, {bird_height}]")
    
    print("\n-----------------------------------------------------------------")
    print("Setup complete.")


if __name__ == "__main__":
    main()