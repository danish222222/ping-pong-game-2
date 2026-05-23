
from pygame import *
from random import randint 

#buat jendela
window = display.set_mode((700,500))
display.set_caption("Shooter")
fps = time.Clock()

bg = image.load("galaxy.jpg")
background = transform.scale(bg,(700,500))


#music
##mixer.music.load("space.ogg")
#mixer.music.play

#music
##mixer.music.load("fire.ogg")
#mixer.music.play

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset (self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5 :
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 80 :
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet("bullet.png",self.rect.x,self.rect.y,5)
        bullets.add(bullet)

class Enemy(GameSprite):
    direction = "left"
    def update(self):
        self.rect.y += self.speed
        global missed
        if self.rect.y >= 500:
            self.rect.x = randint(5,700-5)
            self.rect.y = 0
            missed += 1

class Bullet (GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()

#global variabel
missed = 0
score = 0
finish = False

#font
font.init()
font1 = font.Font(None,24)
font2 = font.Font(None,60)

#OBJECT PLAYER / ENEMY 
p1 = Player("rocket.png",700/2,500-70,3)

#object enemy
enemys = sprite.Group()
bullets = sprite.Group()
for i in range(1, 6):
    e1 = Enemy("ufo.png", randint(80, 700 - 80), -40,  randint(1, 5))
    enemys.add(e1)

game = True
while game is True:
    

    if not finish:
        window.blit(background, (0,0))
        enemys.draw(window)
        enemys.update() 
        p1.reset()
        p1.update()

        collides = sprite.groupcollide(enemys, bullets, True, True)
        for c in collides:
            score = score + 1
            e1 = Enemy("ufo.png", randint(80, 700 - 80), -40,  randint(1, 5))
            enemys.add(e1)

        if sprite.spritecollide(p1, enemys, False) or  missed > 3 :
            finish = True
            lose = font2.render("You lose",1,(255,0,0))
            window.blit(lose,(290,250))

        if score > 10 :
            finish = True
            win = font2.render("You win",1,(255,255,0))
            window.blit(win,(290,250))   




        bullets.update()
        bullets.draw(window)

        missed_font = font1.render("Missed:"+str(missed),1,(255,255,255))
        score_font = font1.render("Score:"+str(score),1,(255,255,255))
        window.blit(missed_font,(20,50))
        window.blit(score_font,(20,20))

    for e in event.get() :
        if e.type == QUIT :
            game = False

        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                p1.fire()
                #fire_sound.play()


    fps.tick(60)

    display.update()