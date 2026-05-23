import pygame
pygame.init()

clock = pygame.time.Clock()

screen = pygame.display.set_mode((618, 359))
pygame.display.set_caption("Avoid&Kill")

icon = pygame.image.load("Images/image.png")
pygame.display.set_icon(icon)

bg = pygame.image.load('Images/backround game.png')
bg_sound = pygame.mixer.Sound('sounds/backround.mp3')
bg_sound.play(-1)

player = pygame.image.load('Images/right stand.png').convert_alpha()
player_hp = 3

enemy = pygame.image.load('Images/enemy.png').convert_alpha()
enemyTimer = pygame.USEREVENT + 1
pygame.time.set_timer(enemyTimer, 2000)
enemy_list_in_game = []

bullet = pygame.image.load('Images/bullet.png').convert_alpha()
bullets = []
bullets_left = 10
kill_count = 0
missed_ghosts = 0

start_time = pygame.time.get_ticks()
final_time = 0

walk_left = [pygame.image.load('Images/left_stand.png').convert_alpha(), 
             pygame.image.load('Images/left_run.png').convert_alpha(),
             pygame.image.load('Images/left stand 2.png').convert_alpha(),
             pygame.image.load('Images/left run 2.png').convert_alpha()]

walk_right = [pygame.image.load('Images/right stand.png').convert_alpha(), 
             pygame.image.load('Images/right run.png').convert_alpha(),
             pygame.image.load('Images/right stand 2.png').convert_alpha(),
             pygame.image.load('Images/right run 2.png').convert_alpha()]

player_count_ani = 0
bg_x = 0

facing_right = True

player_speed = 5
player_x = 150
player_y = 250

is_jump = False
jump_count = 7

gamePlay = True

label = pygame.font.Font('aa.ttf', 30)
lose_label = label.render('You lose!', True, (193, 196, 199))
smalllabel = pygame.font.Font('aa.ttf', 15)

restart_label = label.render('Play again', True, (115, 132, 148))
restart_label_rect = restart_label.get_rect(topleft=(180,150))

class Enemy:
    def __init__(self):
        self.rect = enemy.get_rect(topleft=(620, 250))
        self.passed = False

running = True
while running:
    if gamePlay:
        time_now = (pygame.time.get_ticks() - start_time) // 1000

    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + 618, 0))
    screen.blit(walk_right[player_count_ani],(player_x,player_y))

    kills_text = smalllabel.render(f'Kills: {kill_count}', True, (255,255,255))
    bullets_text = smalllabel.render(f'Bullets: {bullets_left}', True, (255,255,255))
    miss_text = smalllabel.render(f'Survived: {missed_ghosts+kill_count}', True, (255,255,255))
    time_text = smalllabel.render(f'Time: {time_now}', True, (255,255,255))
    hp_text = smalllabel.render(f'HP: {player_hp}', True, (255,255,255))

    if gamePlay: 
        time_now = (pygame.time.get_ticks() - start_time) // 1000
        playerRect = walk_right[0].get_rect(topleft=(player_x, player_y)).inflate(-15, -5)
        if enemy_list_in_game:
            for i in range(len(enemy_list_in_game)-1,-1, -1):
                el = enemy_list_in_game[i]
                el.rect.x -= 10
                screen.blit(enemy, el.rect.topleft)
                if not el.passed and el.rect.right < playerRect.left:
                    missed_ghosts += 1
                    el.passed = True
                if el.rect.x < -50:
                    enemy_list_in_game.pop(i)
                    continue
                if playerRect.colliderect(el.rect.inflate(-10, -10)):
                    enemy_list_in_game.pop(i)
                    player_hp -= 1
                    if player_hp <= 0:
                        gamePlay = False
                        final_time = time_now

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            screen.blit(walk_left[player_count_ani],(player_x,player_y))
        else:
            screen.blit(walk_right[player_count_ani],(player_x,player_y))
            
        if keys[pygame.K_a] and player_x > 20:
            player_x -= player_speed
            bg_x += 4

        if bg_x == 618:
            bg_x = 0
        elif keys[pygame.K_d] and player_x < 400:
            player_x += player_speed
        if not is_jump:
            if keys[pygame.K_SPACE]:
                is_jump = True
        else:
            if jump_count >= -7:
                if jump_count > 0:
                    player_y -= (jump_count ** 2) / 2
                else:
                    player_y += (jump_count ** 2) / 2
                jump_count -= 1         
            else:
                is_jump = False
                jump_count = 7

        if player_count_ani == 3:
            player_count_ani = 0
        else:
            player_count_ani += 1
        bg_x -= 2

        if bg_x == -618:
            bg_x = 0
        if bullets:
            for i in range(len(bullets) - 1, -1, -1):
                el = bullets[i]
                screen.blit(bullet, (el.x, el.y))
                el.x += 4
                if el.x > 630:
                    bullets.pop(i)
                    continue
                hit = False
                for j in range(len(enemy_list_in_game) - 1, -1, -1):
                    if el.colliderect(enemy_list_in_game[j].rect):
                        enemy_list_in_game.pop(j)
                        kill_count += 1
                        hit = True
                        break
                if hit:
                    bullets.pop(i)

        screen.blit(kills_text, (500, 10))
        screen.blit(bullets_text, (500, 30))
        screen.blit(miss_text, (500, 50))
        screen.blit(time_text, (500, 70))
        screen.blit(hp_text, (500, 90))
    else:                               
        screen.fill((87, 88, 89))
        screen.blit(lose_label, (230, 80))
        screen.blit(restart_label, restart_label_rect)
        screen.blit(kills_text, (250, 230))
        screen.blit(miss_text, (250, 255))
        screen.blit(time_text, (250, 280))
        screen.blit(hp_text, (250, 295))
        mouse = pygame.mouse.get_pos()

        if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            gamePlay = True
            player_x = 150
            player_y = 250 
            is_jump = False 
            jump_count = 7
            enemy_list_in_game.clear()
            bullets.clear()
            bullets_left = 10
            kill_count = 0
            missed_ghosts = 0
            start_time = pygame.time.get_ticks()
            player_hp = 3

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()

        if event.type == enemyTimer and gamePlay:
            enemy_list_in_game.append(Enemy())

        if gamePlay and event.type == pygame.KEYUP and event.key == pygame.K_b and bullets_left > 0:
            bullets.append(bullet.get_rect(topleft=(player_x + 30, player_y + 10)))
            bullets_left -= 1  

    clock.tick(15)

  
    