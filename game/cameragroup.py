import pygame

class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        self.pos = (0, 0)
        
    def draw(self, surf):
        for sprite in self.sprites():
            rect = sprite.rect.move(-self.pos[0] + 640/2, -self.pos[1] + 360/2)
            
            surf.blit(sprite.image, rect)
            
