import pygame, random
import os
import time

# Initialize pygame
pygame.init()

# Functions with global var for now
# Ball behaviour, starts the movement, checks if the ball collides with players or hits the wall
def ball_bounce():
    global ball_speed_x, ball_speed_y, player_left_score, player_right_score
    if playing == True and reset == False:
        ball.x += ball_speed_x
        ball.y += ball_speed_y

    if ball.left <= 0:
        player_right_score += 1
        ball_reset()
        players_reset()
        if player_right_score <= 4:
            score_sound.play()
        else:
            finish_sound.play()

    if ball.right >= WINDOW_WIDTH:
        player_left_score += 1
        ball_reset()
        players_reset()
        if player_left_score <= 4:
            score_sound.play()
        else:
            finish_sound.play()

    # Reverts the y ball direction if it hits the game windows top or bottom 
    if ball.top <= 0 or ball.bottom >= WINDOW_HEIGHT:
        ball_speed_y *= -1

    # Reverts the x ball direction if it hits a player
    if ball.colliderect(player_left) or ball.colliderect(player_right):
        hit_sound.play()
        ball_speed_x *= -1

# Resets the ball to the center and stops the movement and randomizes the movement
def ball_reset():
    global ball_speed_x, ball_speed_y, reset
    ball.center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2)
    ball_speed_x *= random.choice((1,-1))
    ball_speed_y *= random.choice((1,-1))
    reset = True

# Resets the players to the startingpositions and stops the movement
def players_reset():
    global player_speed_left, player_speed_right
    player_left.midleft = (10, WINDOW_HEIGHT/2)
    player_right.midright = (WINDOW_WIDTH-10, WINDOW_HEIGHT/2)
    player_speed_left = 0
    player_speed_right = 0

# Resets the score to 0
def score_reset():
    global player_left_score, player_right_score
    player_left_score = 0
    player_right_score = 0

# Checks if the players goes beyond the bound and resets the pos
def player_boundaries():
    if player_left.top <= 0:
        player_left.top = 0
    elif player_left.bottom >= WINDOW_HEIGHT:
        player_left.bottom = WINDOW_HEIGHT
    elif player_right.top <= 0:
        player_right.top = 0
    elif player_right.bottom >= WINDOW_HEIGHT:
        player_right.bottom = WINDOW_HEIGHT

# Gets the player name and returns it
def get_player_name(text,nr):
    max_length = 15
    placeholder = " . . . ."
    text = placeholder
    start = score_font.render(f'Enter Your Name {nr}', False, white)
    active = True
    while active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN: # If a key is pressed
                if text == placeholder:
                    text = "" # Empty the text
                if event.key == pygame.K_BACKSPACE:
                    text = text[:-1] # Remove the last character
                elif event.key == pygame.K_RETURN: # If the key is enter
                    if not text == "":
                        active = False
                else:
                    if len(text) < max_length: # If the text is not longer than the max length
                        text += event.unicode # unicode is the character that was pressed

        txt_surface = score_font.render(text, False, white)
        text_y = input_box.y + input_box.height/2 - txt_surface.get_height()/2
        window.fill(background_color)
        window.blit(game_name, (WINDOW_WIDTH//2 - game_name.get_width() // 2, 100))
        window.blit(start, (WINDOW_WIDTH//2 - start.get_width() // 2, 240))
        window.blit(txt_surface, (input_box.x+5, text_y))
        pygame.draw.rect(window, white, input_box, 2)
        pygame.display.flip()
    return text

# Loads the txt file with the scores and returns the list
def load_scores():
    if os.path.exists(score_file): # Check if the file exists
        with open(score_file, 'r') as file:
            scores = [line.strip().split(',') for line in file] # Split each line into a list
            return [(s[0], float(s[1])) for s in scores] # Convert the second element to a float
    else:
        return []

# Saves the scores to the txt file
def save_scores(scores):
    with open(score_file, 'w') as file:
        for name, match_time in scores:
            file.write(f'{name}, {match_time}\n')

# Updates the scores and sorts them and only keeps the top 5
def update_scores(name, match_time):
    scores = load_scores()
    match_time = round(float(match_time), 2)
    scores.append((name, match_time))
    scores.sort(key=lambda s: s[1]) # sort by match_time, 1 index in the list, 0 is name
    scores = scores[:5] # only keep the top 5 scores using slicing
    save_scores(scores)

# Set up the game clock
clock = pygame.time.Clock()

# Set up the game window
WINDOW_WIDTH = 950
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Pong")

# Set up the ball and players by directly creating rectangles, first position then own size
ball = pygame.Rect(WINDOW_WIDTH/2-10, WINDOW_HEIGHT/2-10, 20, 20)
player_right = pygame.Rect(WINDOW_WIDTH-25, WINDOW_HEIGHT/2-45, 15, 90)
player_left = pygame.Rect(10, WINDOW_HEIGHT/2-45, 15, 90)

# Defines the used colors with rgb
background_color = (37,37,38)
white = (255,255,255)

# Loading all the sounds and font
hit_sound = pygame.mixer.Sound('sounds/hit.mp3')
score_sound = pygame.mixer.Sound('sounds/score.mp3')
finish_sound = pygame.mixer.Sound('sounds/finish.mp3')
score_font = pygame.font.Font('font/Pixeltype.ttf', 40)
game_over_font = pygame.font.Font('font/Pixeltype.ttf', 80)
input_box = pygame.Rect(WINDOW_WIDTH/2-150, WINDOW_HEIGHT/2-25, 300, 50)

# Variable for starting the game and other game variables
reset = True
playing = False
game_over = False
score_saved = False
score_file = "scores.txt"
ball_speed_x = 6 * random.choice((1,-1))
ball_speed_y = 6 * random.choice((1,-1))
player_speed_left = 0
player_speed_right = 0
player_left_score = 0
player_right_score = 0
start_time = None
start = score_font.render(f'Press Enter To Start', False, white)
game_name = game_over_font.render(f'PONG',False, white)

# Main game loop
running = True
# Get the player names
player_left_name = get_player_name("","Player 1")
player_right_name = get_player_name("","Player 2")
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Start the game if enter is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and (playing == False or game_over):
                playing = True
                game_over = False
                score_saved = False
                score_reset() # Reset the score
                start_time = time.time() # Save the start time

        # Reset the game if space is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and playing and reset and game_over == False:
                reset = False

        # Handle keypresses for both players
        if playing and reset == False:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    player_speed_left -= 7
                elif event.key == pygame.K_s:
                    player_speed_left += 7
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    player_speed_left += 7
                elif event.key == pygame.K_s:
                    player_speed_left -= 7

        if playing and reset == False:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN or event.key == pygame.K_k:
                    player_speed_right += 7
                elif event.key == pygame.K_UP or event.key == pygame.K_i:
                    player_speed_right -= 7
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN or event.key == pygame.K_k:
                    player_speed_right -= 7
                elif event.key == pygame.K_UP or event.key == pygame.K_i:
                    player_speed_right += 7

    # Calling the functions
    ball_bounce()
    player_boundaries()

    # Updating the player movement
    player_left.y += player_speed_left
    player_right.y += player_speed_right

    window.fill(background_color)

    if playing:
        # Drawing and coloring the rectangles and the ball as a ellipse, and the middle line
        pygame.draw.rect(window, white, player_left)
        pygame.draw.rect(window, white, player_right)
        pygame.draw.ellipse(window, white, ball)
        pygame.draw.aaline(window, white, (WINDOW_WIDTH/2,0), (WINDOW_WIDTH/2, WINDOW_HEIGHT))

        # Drawing and updating the score
        player_left_text = score_font.render(f'{player_left_score}', False, white)
        window.blit(player_left_text,(WINDOW_WIDTH/2-60, WINDOW_HEIGHT/2-20))

        player_right_text = score_font.render(f'{player_right_score}', False, white)
        window.blit(player_right_text,(WINDOW_WIDTH/2+50, WINDOW_HEIGHT/2-20))

        # Drawing the reset text
        if reset and player_left_score == 0 and player_right_score == 0:
            reset_text = score_font.render(f'Press Space', False, white)
            window.blit(reset_text, (WINDOW_WIDTH//2 - reset_text.get_width() // 2, 240))
    else:
        # Drawing the start screen
        instructions_left = score_font.render(f'Left Player = W & S Key', False, white)
        instructions_right = score_font.render(f'Right Player = I & K or Arrowkeys', False, white)
        window.blit(game_name, (WINDOW_WIDTH//2 - game_name.get_width() // 2, 120))
        window.blit(instructions_left,(WINDOW_WIDTH//2 - instructions_left.get_width() // 2, 280))
        window.blit(instructions_right,(WINDOW_WIDTH//2 - instructions_right.get_width() // 2, 340))
        window.blit(start, (WINDOW_WIDTH//2 - start.get_width() // 2, 460))

    # Checking the score and stopping the game if it reaches 5
    if player_left_score == 5 or player_right_score == 5:
        game_over = True

    # Checking if the game is over, save the time, update the scores, displaying the game over screen and the winner
    if game_over:
        # Only save the time and score once
        if start_time is not None and score_saved == False:
            end_time = time.time()
            match_time = end_time - start_time
            start_time = None
            if player_left_score == 5:
                update_scores(player_left_name, match_time)
            elif player_right_score == 5:
                update_scores(player_right_name, match_time)
            score_saved = True

        scores = load_scores()
        scores.sort(key=lambda s: s[1]) # Sort by match_time, 1 index in the list, 0 is name

        window.fill(background_color)

        # Drawing the game over screen
        winner_text = None
        if player_left_score == 5:
            winner_text = game_over_font.render(f'The Winner is {player_left_name}', False, white)
        elif player_right_score == 5:
            winner_text = game_over_font.render(f'The Winner is {player_right_name}', False, white)
        window.blit(winner_text,(WINDOW_WIDTH//2 - winner_text.get_width() // 2, 100))

        scoreboard_text = score_font.render(f'--  Scoreboard  --', False, white)
        window.blit(scoreboard_text,(WINDOW_WIDTH//2 - scoreboard_text.get_width() // 2, 200))
        for word, (name, match_time) in enumerate(scores): # enumerate gives the index and the value
            score_text = score_font.render(f'{name}  -  {match_time}s', False, white)
            window.blit(score_text,(WINDOW_WIDTH//2 - score_text.get_width() // 2, 255+ word *40))

        window.blit(start,(WINDOW_WIDTH//2 - start.get_width() // 2, 500))

    # Redrawing entire screen with each tick
    pygame.display.update()

    # Frames per second
    clock.tick(60)

# Quit pygame
pygame.quit()