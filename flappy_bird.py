import pygame
import random
import sys

# Başlat
pygame.init()
genislik = 400
yukseklik = 600
ekran = pygame.display.set_mode((genislik, yukseklik))
pygame.display.set_caption("Flappy Bird")

# Renkler
beyaz = (255, 255, 255)
mavi = (0, 150, 255)
yesil = (0, 255, 0)

# Kuş
kus = pygame.Rect(100, 250, 30, 30)
yercekimi = 0
atlama_gucu = -10

# Borular
boru_genislik = 70
boru_bosluk = 200
borular = []

# Zaman
saat = pygame.time.Clock()
puan = 0
font = pygame.font.SysFont(None, 48)

def boru_olustur():
    yukseklik_ust = random.randint(50, 400)
    borular.append(pygame.Rect(genislik, 0, boru_genislik, yukseklik_ust))
    borular.append(pygame.Rect(genislik, yukseklik_ust + boru_bosluk, boru_genislik, yukseklik - yukseklik_ust - boru_bosluk))

def oyunu_yeniden_baslat():
    global kus, yercekimi, borular, puan
    kus = pygame.Rect(100, 250, 30, 30)
    yercekimi = 0
    borular.clear()
    puan = 0
    boru_olustur()

boru_olustur()

# Ana döngü
while True:
    ekran.fill(mavi)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                yercekimi = atlama_gucu

    yercekimi += 0.5
    kus.y += int(yercekimi)

    # Kuş çiz
    pygame.draw.rect(ekran, beyaz, kus)

    # Boruları güncelle
    for boru in borular:
        boru.x -= 3
        pygame.draw.rect(ekran, yesil, boru)

    # Yeni boru
    if borular[-1].x < genislik - 200:
        boru_olustur()

    # Eski boruları sil
    if borular[0].x < -boru_genislik:
        borular.pop(0)
        borular.pop(0)
        puan += 1

    # Çarpışma kontrolü
    for boru in borular:
        if kus.colliderect(boru):
            oyunu_yeniden_baslat()

    if kus.y > yukseklik or kus.y < 0:
        oyunu_yeniden_baslat()

    # Puan
    puan_goster = font.render(str(puan), True, beyaz)
    ekran.blit(puan_goster, (genislik//2, 20))

    pygame.display.update()
    saat.tick(60)
