import pygame

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Harlem Renaissance")

clock = pygame.time.Clock()

# 5. Game variables
running = True
player = pygame.Rect(100, 400, 50, 80)
speed = 5 
ground = pygame.Rect(0, 550, 800, 50)
GREEN = (0, 255, 0)
gravity = 0.5
vertical_velocity = 0
jump_strength = -12
on_ground = False
platforms = [
    pygame.Rect(200, 450, 150, 20),
    pygame.Rect(400, 350, 150, 20),
    pygame.Rect(600, 250, 150, 20)
]


coins = [
    pygame.Rect(225, 410, 20, 20),
    pygame.Rect(300, 410, 20, 20),
    pygame.Rect(425, 310, 20, 20),
    pygame.Rect(625, 210, 20, 20)
    
]
score = 0 
font = pygame.font.SysFont("Arial", 32)
win_font = pygame.font.SysFont("Arial", 64)
# create your obstacles
obstacles = [
        pygame.Rect(300, 510, 60, 40),
        pygame.Rect(500, 510, 60, 40)
  ]
finish_line = pygame.Rect(700, 150, 20, 100)

game_won = False

#Background art
spikes = pygame.image.load("assets/backgrounds/spikes.png").convert_alpha()
spike_scale = pygame.transform.scale(spikes, (60, 40))


platform_txt = pygame.image.load("assets/backgrounds/platform.png").convert_alpha()
platform_scale = pygame.transform.scale(platform_txt, (150, 20))

grass_txt = pygame.image.load("assets/backgrounds/ground.jpeg").convert_alpha()
grass_scale = pygame.transform.scale(grass_txt, (800, 50))

background_art = pygame.image.load("assets/backgrounds/images-3.png").convert_alpha()
background_scale = pygame.transform.scale(background_art, (800, 600))
# RUNNING ANIMATION SEQUENCE
run_sheet = pygame.image.load("assets/sprites/RUN.png").convert_alpha()
run_sheetwidth = run_sheet.get_width()
run_sheetheight = run_sheet.get_height()

r_frame_count = 16
r_frame_width = run_sheetwidth // r_frame_count
r_frame_height = run_sheetheight

run_frames = []

for r_frames in range(r_frame_count):
    x =  r_frames * r_frame_width
    r_frame = run_sheet.subsurface((x, 0, r_frame_width, r_frame_height))

    r_frame = pygame.transform.scale(r_frame, (r_frame_width *2, r_frame_height *2))

    run_frames.append(r_frame)

print(len(run_frames))
 # IDLE ANIMATION SEQUENCE   
idle_sheet = pygame.image.load("assets/sprites/IDLE.png").convert_alpha()
sheet_width = idle_sheet.get_width()
sheet_height = idle_sheet.get_height()

frame_count = 10
frame_width = sheet_width // frame_count
frame_height = sheet_height

idle_frames = []

for frames in range(frame_count):
    x = frames * frame_width

    frame = idle_sheet.subsurface((x, 0, frame_width, frame_height))

    frame = pygame.transform.scale(frame, (frame_width * 2, frame_height * 2))

    idle_frames.append(frame)
# idle animation variables

current_frame = 0
animation_speed = 0.17
animation_timer = 0 

active_frames = idle_frames
previous_frames = idle_frames

facing_right = True

# 6. Game loop
while running:
 
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
 
    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT] or keys[pygame.K_LEFT]:
        active_frames = run_frames



    else:
        active_frames = idle_frames
        
    if active_frames is not previous_frames:

        current_frame = 0
        animation_timer = 0
        previous_frames = active_frames

    # update animation timer
    animation_timer += animation_speed

    if animation_timer >= 1:
        current_frame += 1
        animation_timer -= 1

        if current_frame >= len(active_frames):
            current_frame = 0


    if not game_won:
        if keys[pygame.K_RIGHT]:
            player.x += speed 
            facing_right = True
        if keys[pygame.K_LEFT]:
            player.x -= speed
            facing_right = False

    # Jumping
        if keys[pygame.K_SPACE] and on_ground:
            vertical_velocity = jump_strength
            on_ground = False 

        on_ground = False
    # gravity
        previous_bottom = player.bottom
        vertical_velocity += gravity
        player.y += vertical_velocity

        for platform in platforms:
         if player.colliderect(platform) and vertical_velocity > 0 and previous_bottom <= platform.top:
            player.bottom = platform.top
            vertical_velocity = 0
            on_ground = True
    # Collection Function
        for coin in coins[:]:
            if player.colliderect(coin):
                coins.remove(coin)
                score += 1
                print(f"Score: {score}")
    # respawn function
    # Obstacle collision and respawning
        for obstacle in obstacles:
         if player.colliderect(obstacle):
            player.x = 100
            player.y = 400
            vertical_velocity = 0
            on_ground = False
            print("Player respawned!")
    # finish line programming
        if player.colliderect(finish_line) and not game_won:
            game_won = True
  


    # ground collision
        if player.bottom >= ground.top:
            player.bottom = ground.top
            vertical_velocity = 0
            on_ground = True



        if player.x < 0:
            player.x = 0

        if player.right > width:
            player.right = width

        if player.top < 0:
            player.top = 0

        if player.bottom > height:
            player.bottom = height


    # Update game logic

    # Draw everything
    screen.blit(background_scale, (0, 0))
    screen.blit(grass_scale, (0,550))

    image = active_frames[current_frame]
    # Directional flipping
    if facing_right == False:
        image = pygame.transform.flip(image, True, False)

    bounds = image.get_bounding_rect()

    screen.blit(image, (
    player.centerx - bounds.centerx,
    player.bottom - bounds.bottom
    ))

    for platform in platforms:
        screen.blit(platform_scale, (platform.x, platform.y))
    for coin in coins:
        pygame.draw.circle(screen, 'yellow', coin.center, 10)
    score_text = font.render(f"Score: {score}", True, "white")
    screen.blit(score_text, (10,10))
    for obstacle in obstacles:
        screen.blit(spike_scale, (obstacle.x, obstacle.y))
    pygame.draw.rect(screen, 'cyan', finish_line)
    # Display victory message
    if game_won:
        win_text = win_font.render("YOU WIN!", True, 'green')
        screen.blit(win_text, (250, 250))
    # Refresh the screen
    pygame.display.flip()

    # Limit frame rate
    clock.tick(60)

# 7. Close the game
pygame.quit()
