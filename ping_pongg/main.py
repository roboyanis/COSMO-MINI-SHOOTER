from pygame import *
clock = time.Clock()
win_width = 700
win_height = 500
window = display.set_mode(
    (win_width, win_height)
)
background = transform.scale(
    image.load('back.jpg'),
    (win_width, win_height)
)
FPS = 60
game = True
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player1(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y< win_width - 80:
            self.rect.y += self.speed
class Player2(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_width - 80:
            self.rect.y += self.speed
finish = False
sprite1 = Player1('r.png', 100, 400, 10)
sprite2 = Player2('r2.png', 500, 400, 10)
sprite3 = GameSprite('ball12.png', 300, 300, 0)
speed_x = 3
speed_y = 3
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        sprite3.rect.x += speed_x
        sprite3.rect.y += speed_y
        if sprite3.rect.y > win_height-50 or sprite3.rect.y < 0:
            speed_y *= -1
        if sprite.collide_rect(sprite1, sprite3) or sprite.collide_rect(sprite2, sprite3):
            speed_x *= -1
        if sprite3.rect.x > win_width-50 or sprite3.rect.x < 0:
            finish = True
        window.blit(background, (0, 0))
        sprite1.update()
        sprite1.reset()
        sprite2.update()
        sprite2.reset()
        sprite3.reset()
        display.update()
        clock.tick(FPS)
