import pygame, sys, random

def ball_animation():
	global ball_speed_x, ball_speed_y, player_score, opponent_score, score_time, ball_speed_multiplier

	ball.x += ball_speed_x * ball_speed_multiplier
	ball.y += ball_speed_y * ball_speed_multiplier

	if ball.top <= 0 or ball.bottom >= screen_height:
		ball_speed_y *= -1

	if ball.left <= 0:
		player_score += 1
		score_time = pygame.time.get_ticks()
		ball_speed_multiplier = 1.0 

	if ball.right >= screen_width:
		opponent_score += 1
		score_time = pygame.time.get_ticks()
		ball_speed_multiplier = 1.0 

	if ball.colliderect(player) or ball.colliderect(opponent):
		ball_speed_x *= -1

def ball_start():
	# FIX: Added global declarations so the function modifies the main game variables
	global ball_speed_x, ball_speed_y, score_time

	current_time = pygame.time.get_ticks()
	ball.center = (screen_width/2, screen_height/2)

	if current_time - score_time < 700:
		number_three = game_font.render("3",False,light_grey)
		screen.blit(number_three,(screen_width/2 - 10, screen_height/2 + 20))
	if 700 < current_time - score_time < 1400:
		number_two = game_font.render("2",False,light_grey)
		screen.blit(number_two,(screen_width/2 - 10, screen_height/2 + 20))
	if 1400 < current_time - score_time < 2100:
		number_one = game_font.render("1",False,light_grey)
		screen.blit(number_one,(screen_width/2 - 10, screen_height/2 + 20))

	if current_time - score_time < 2100:
		ball_speed_y, ball_speed_x = 0,0
	else:
		ball_speed_x = 5 * random.choice((1,-1))
		ball_speed_y = 5 * random.choice((1,-1))
		score_time = None

pygame.init()
clock = pygame.time.Clock()

screen_width = 1024
screen_height = 768
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption('Pong')

light_grey = (200,200,200)
bg_color = pygame.Color('grey12')

ball = pygame.Rect(screen_width / 2 - 15, screen_height / 2 - 15, 30, 30)
player = pygame.Rect(screen_width - 20, screen_height / 2 - 70, 10,140)
opponent = pygame.Rect(10, screen_height / 2 - 70, 10,140)

base_ball_speed = 5
ball_speed_x = base_ball_speed * random.choice((1,-1))
ball_speed_y = base_ball_speed * random.choice((1,-1))
player_speed = 0
opponent_speed = 0
ball_speed_multiplier = 1.0
ball_acceleration = 0.0005

player_score = 0
opponent_score = 0
game_font = pygame.font.Font("freesansbold.ttf", 32)

score_time = True

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_UP:
				player_speed -= 8
			if event.key == pygame.K_DOWN:
				player_speed += 8
			if event.key == pygame.K_w:
				opponent_speed -= 8
			if event.key == pygame.K_s:
				opponent_speed += 8
		if event.type == pygame.KEYUP:
			if event.key == pygame.K_UP:
				player_speed += 8
			if event.key == pygame.K_DOWN:
				player_speed -= 8
			if event.key == pygame.K_w:
				opponent_speed += 8
			if event.key == pygame.K_s:
				opponent_speed -= 8
	
	ball_animation()

	player.y += player_speed
	if player.top <= 0:
		player.top = 0
	if player.bottom >= screen_height:
		player.bottom = screen_height

	opponent.y += opponent_speed
	if opponent.top <= 0:
		opponent.top = 0
	if opponent.bottom >= screen_height:
		opponent.bottom = screen_height

	if not score_time:
		ball_speed_multiplier += ball_acceleration

	screen.fill(bg_color)
	pygame.draw.rect(screen, light_grey, player)
	pygame.draw.rect(screen, light_grey, opponent)
	pygame.draw.ellipse(screen, light_grey, ball)
	pygame.draw.aaline(screen, light_grey, (screen_width / 2, 0),(screen_width / 2, screen_height))

	if score_time:
		ball_start()

	player_text = game_font.render(f"{player_score}",False,light_grey)
	screen.blit(player_text,(screen_width/2 + 20, screen_height/2))

	opponent_text = game_font.render(f"{opponent_score}",False,light_grey)
	screen.blit(opponent_text,(screen_width/2 - 30, screen_height/2))

	pygame.display.flip()
	clock.tick(60)