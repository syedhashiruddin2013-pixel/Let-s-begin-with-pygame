import pygame

pygame.init()
screenwidth=500
screenheight=500
screen=pygame.display.set_mode((screenwidth,screenheight))
pygame.display.set_caption("Add image and background image")

bg=pygame.image.load("backg.jpg")
bg_image=pygame.transform.scale(bg.convert(),(screenwidth,screenheight))

pikachuu=pygame.image.load("pikachuu.png")
pikachuu_image=pygame.transform.scale(pikachuu.convert_alpha(),(200,200))

pikachuu_rect=pikachuu_image.get_rect(center=(screenwidth//2,screenheight//2-30))

done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True

        screen.blit(bg_image,(0,0))
        screen.blit(pikachuu_image,pikachuu_rect)
        pygame.display.flip()