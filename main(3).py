import random
import pygame

rock

class Button():
    def _init_(self,x,y,pos,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.pos = pos
    def clicked (self,pos):
        self.pos = pygame.mouse.get.pos
        if self.pos[0] > self.x + self.pos[0]  < self.x + self.width:
            if self.pos[1] > self.y + self.pos[0] < self.y + self.height:
                return True
            return False
        class RpsGame ():
            def _init_(self):
                pygame.init()
                self.screen = pygame.display.set_model((960,640))
                pygame.display.set_caption("RPS Smasher")
                self.bg = pygame.image.load("background.jpg").convert_alpha(.self.r_btn)=
                