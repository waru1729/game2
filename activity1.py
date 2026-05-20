import pygame
import random
import math
screenwidth=800
screenheight=500
playerstartx=370
playerstarty=380
enemystartymin=50
enenemystartymax=150
enemyspeedx=4
enemyspeedy=40
bulletspeedy=10
collisiondistance=27
pygame.init()
screen=pygame.display.set_mode(screenwidth,screenheight)
background=pygame.image.load("BACKG.png")
pygame.display.set_caption("dessert tom and jerry")
icon=pygame.image.load("ufoo.png")
pygame.display.set_icon(icon)
playerimg=pygame.image.load("P.jpeg")
playerx=playerstartx
playery=playerstarty
playerx_change=0
enemyimg=[]
enemyx=[]
enemyy=[]
enemyx_change=[]
enemyy_change=[]
numofenemys=6
for i in range(numofenemys):
    enemyimg.append(pygame.image.load("E.png"))
    enemyx.append(random.randint(enemystartymin,enemystartymax))