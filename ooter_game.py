from pygame import *
from random import randint

lost = 0
score = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, width, hight, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, hight))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 65:
            self.rect.x += self.speed
    
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(60, 640)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

win_width = 700
win_height = 500
display.set_caption('Shooter')
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load('realistic-galaxy-background_493206-2121.jpg'), (win_width, win_height))

ship = Player('pngtree-blast-off-spaceship-preparing-for-takeoff-png-image_13900840.png', 5, 430, 60, 60, 8)

font.init()
font_1 = font.Font(None, 60)

mixer.init()
mixer.music.load('tranquil-waves_92239.ogg')
mixer.music.play()
shoot = mixer.Sound('aug_boltpull.mp3')     


font.init()
font_1 = font.Font(None, 50)
font_2 = font.Font(None, 70)
win = font_2.render('You win!', True, (255, 215, 0))
lose = font_2.render('You lose!', True, (255, 0, 0))

finish = False
run = True

monsters = sprite.Group()
for _ in range(5):
    monster = Enemy('ufo.png', randint(60, 640), -40, 65, 65, randint(1, 5))
    monsters.add(monster)

bullets = sprite.Group()

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False   
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                ship.fire() 
                shoot.play()

    if not finish:
        window.blit(background, (0, 0))
        
        text = font_1.render(f'Счет:{score}', 1, (255, 255, 255))
        window.blit(text, (10, 20))
        
        text = font_1.render(f'Пропущено:{lost}', 1, (255, 255, 255))
        window.blit(text, (10, 50))
        
        ship.update()
        ship.reset()
        monsters.update()
        monsters.draw(window)
        bullets.update()
        bullets.draw(window)
        
        collides = sprite.groupcollide(bullets, monsters, True, True)
        for collide in collides:
            monster = Enemy('ufo.png', randint(60, 640), -40, 65, 65, randint(1, 5))
            monsters.add(monster) 
            score += 1

        if sprite.spritecollide(ship, monsters, False) or lost >= 5:
                finish = True
                window.blit(lose, (225, 240))
            
        if score >= 10:
            finish = True
            window.blit(win, (225, 240))

        display.update()
    else:
        lost = 0
        score = 0
        finish = True
        for bullet in bullets:
            bullet.kill()
        for monster in monsters:
            monster.kill()
        for _ in range(5):
            monster = Enemy('ufo.png', randint(60, 640), -40, 65, 65, randint(1, 5))
            monsters.add(monster)   
    time.delay(30)

