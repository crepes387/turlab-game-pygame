
import pygame
import sys

# <editor-fold desc="setup">
pygame.init()
PanjangWindow, LebarWindow = 1500, 900
window = pygame.display.set_mode((PanjangWindow, LebarWindow))
putih, hitam = (255, 255, 255), (0, 0, 0)
fps = pygame.time.Clock()
# </editor-fold>

# <editor-fold desc="warna">
grey = (100, 100, 100)
biru = (0, 0, 255)
merah = (255, 0, 0)
orange = (0, 200, 255)
orangeT = (255, 200, 0)
# </editor-fold>

#wahana
class wahana():
    def __init__(self):
        self.T1 = pygame.Rect(200, 295, 1500, 10)
        self.T2 = pygame.Rect(0, 590, 1300, 10)
        self.T3 = pygame.Rect(0, 895, 1500, 10)
    def draw(self, window):
        pygame.draw.rect(window, grey, self.T1)
        pygame.draw.rect(window, grey, (0, 295, 150, 10))
        pygame.draw.rect(window, grey, self.T2)
        pygame.draw.rect(window, grey, (1350, 595, 150, 10))
        pygame.draw.rect(window, grey, self.T3)
    def dipijak(self, y):
        if 310 >= y:
            return self.T1
        elif 620 >= y > 310:
            return self.T2
        elif 895 >= y > 620:
            return self.T3
        return self.T3

# pemain
class pemain(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.warna = (100, 200, 255)
        self.x = 1300
        self.y = 180
        self.gerak = 0 #kanan 1 kiri 2 diam 0
        self.start = 0
        self.acuan = 0
        self.font = pygame.font.Font(None, 30)
        self.isJumping = False
        self.sudahL = 0
        self.update_part()
    def update_part(self):
        if self.gerak == 0:
            self.start=0
            self.acuan=0
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganL = pygame.Rect(self.x + 20, self.y , 5, 15)
            self.tanganR = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x, self.y + 20, 8, 15)
            self.kakiL = pygame.Rect(self.x + 12, self.y + 20, 8, 15)
            self.mataR = pygame.Rect(self.x - 2, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 14, self.y - 20, 8, 8)
        elif self.gerak == 1:
            self.animationR()
        elif self.gerak == 2:
            self.animationL()
    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.update_part()
    def draw(self, window):
        pygame.draw.rect(window, self.warna, self.badan)
        pygame.draw.rect(window, self.warna, self.kepala)
        pygame.draw.rect(window, self.warna, self.tanganR)
        pygame.draw.rect(window, self.warna, self.tanganL)
        pygame.draw.rect(window,self.warna,self.kakiR)
        pygame.draw.rect(window, self.warna, self.kakiL)
        pygame.draw.rect(window, hitam, self.mataR)
        pygame.draw.rect(window, hitam, self.mataL)
        pygame.draw.rect(window, hitam, self.badan, width=2)
        pygame.draw.rect(window, hitam, self.kepala, width=2)
        pygame.draw.rect(window, hitam, self.tanganR, width=1)
        pygame.draw.rect(window, hitam, self.tanganL, width=1)
        pygame.draw.rect(window, hitam, self.kakiR, width=1)
        pygame.draw.rect(window, hitam, self.kakiL, width=1)
        self.update_part()
    def handle_input(self, tanah):
        tombol = pygame.key.get_pressed()
        if tombol[pygame.K_RIGHT] and self.tanganR.x >= 0:
            self.gerak = 1
            self.move(5, 0)
        if tombol[pygame.K_LEFT]:
            self.gerak = 2
            self.move(-5, 0)
        if tombol[pygame.K_SPACE]:
            if not self.isJumping and self.y+35 >= tanah.top-5:
                self.isJumping = True
        if tombol[pygame.K_ESCAPE]:
            pygame.quit()
            sys.exit()
        if not tombol[pygame.K_LEFT] and not tombol[pygame.K_RIGHT]:
            self.gerak = 0
    def jump(self):
        if self.isJumping:
            yjump = 100
            self.y -= 10
            self.sudahL += 10
            if self.sudahL == yjump:
                self.isJumping = False
                self.sudahL = 0
    def animationR(self):
        def frame1():
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganR = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.tanganL = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x - 6, self.y + 20, 8, 15)
            self.kakiL = pygame.Rect(self.x + 17, self.y + 17, 15, 8)
            self.mataR = pygame.Rect(self.x + 2, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 18, self.y - 20, 8, 8)
        def frame2():
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganR = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.tanganL = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x - 6, self.y + 20, 8, 15)
            self.kakiL = pygame.Rect(self.x + 17, self.y + 17, 10, 13)
            self.mataR = pygame.Rect(self.x + 2, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 18, self.y - 20, 8, 8)
        def frame3():
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganR = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.tanganL = pygame.Rect(self.x - 5, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x, self.y + 20, 8, 15)
            self.kakiL = pygame.Rect(self.x + 12, self.y + 20, 8, 15)
            self.mataR = pygame.Rect(self.x + 2, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 18, self.y - 20, 8, 8)
        #animation
        if self.start == 0:
            self.start = 1
            self.startR = pygame.time.get_ticks()
        self.acuan = pygame.time.get_ticks()

        if self.acuan - self.startR >= 500:
            self.start = 0
        elif self.acuan - self.startR >= 300:
            frame3()
        elif self.acuan - self.startR >= 150:
            frame2()
        elif self.acuan - self.startR >= 0:
            frame1()
        else:
            self.start = 0
    def animationL(self):
        def frame1():
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganL = pygame.Rect(self.x + 20, self.y, 5, 15)
            self.tanganR = pygame.Rect(self.x + 20, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x - 13, self.y + 20, 15, 8)
            self.kakiL = pygame.Rect(self.x + 18, self.y + 20, 8, 15)
            self.mataR = pygame.Rect(self.x - 6, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 10, self.y - 20, 8, 8)
        def frame2():
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganL = pygame.Rect(self.x + 20, self.y, 5, 15)
            self.tanganR = pygame.Rect(self.x + 20, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x - 10, self.y + 20, 11, 10)
            self.kakiL = pygame.Rect(self.x + 18, self.y + 20, 8, 15)
            self.mataR = pygame.Rect(self.x - 6, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 10, self.y - 20, 8, 8)
        def frame3():
            self.badan = pygame.Rect(self.x, self.y, 20, 20)
            self.kepala = pygame.Rect(self.x - 10, self.y - 30, 40, 30)
            self.tanganL = pygame.Rect(self.x + 20, self.y, 5, 15)
            self.tanganR = pygame.Rect(self.x + 20, self.y, 5, 15)
            self.kakiR = pygame.Rect(self.x, self.y + 20, 8, 15)
            self.kakiL = pygame.Rect(self.x + 12, self.y + 20, 8, 15)
            self.mataR = pygame.Rect(self.x - 6, self.y - 20, 8, 8)
            self.mataL = pygame.Rect(self.x + 10, self.y - 20, 8, 8)
        #animation
        if self.start == 0:
            self.start = 1
            self.startR = pygame.time.get_ticks()
        self.acuan = pygame.time.get_ticks()

        if self.acuan - self.startR >= 500:
            self.start = 0
        elif self.acuan - self.startR >= 300:
            frame3()
        elif self.acuan - self.startR >= 150:
            frame2()
        elif self.acuan - self.startR >= 0:
            frame1()
        else:
            self.start = 0

# main
def main():
    player = pemain()
    bumi = wahana()

    while True:
        window.fill(putih)

        tanah = bumi.dipijak(player.kakiL.bottom)
        bumi.draw(window)

        player.jump()
        player.handle_input(tanah)
        player.draw(window)

        if player.y+35 < tanah.top:
            player.move(0, 5)
            if 200>= player.x >= 150:
                player.move(0, )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        fps.tick(60)
        pygame.display.flip()

if __name__ == '__main__':
    main()