import pygame, random, math, array
pygame.init()
class SinSonido:
    def play(self): pass
    def set_volume(self, v): pass
def tono(f):
    try:
        d = array.array('h', [int(9000*math.sin(i*f/3500)) for i in range(3000)])
        return pygame.mixer.Sound(buffer=d)
    except Exception:
        return SinSonido()
try:
    pygame.mixer.init(22050, -16, 1)
except Exception:
    pass
sonido_moneda = tono(1200)
sonido_salto = tono(500)
sonido_golpe = tono(150)
sonido_gorrion = tono(1800)
musica = [tono(f) for f in [523, 659, 784, 659, 587, 659, 523, 440]]
[m.set_volume(0.3) for m in musica]
nota = 0
ultima_nota = 0
pantalla = pygame.display.set_mode((800, 400))
fuente = pygame.font.Font(None, 48)
reloj = pygame.time.Clock()
pera_y = 270
velocidad_y = 0
en_el_suelo = True
caja_x = 800
puntos = 0
vidas = 3
moneda_x = 600
moneda_y = 180
gorrion_x = 1100
gorrion_y = 200
jugando = True
while jugando:
    if pygame.time.get_ticks() - ultima_nota > 350:
        ultima_nota = pygame.time.get_ticks()
        musica[nota].play()
        nota = (nota + 1) % 8
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False
        if evento.type == pygame.MOUSEBUTTONDOWN and en_el_suelo:
            velocidad_y = -15
            en_el_suelo = False
            sonido_salto.play()
    pera_y += velocidad_y
    velocidad_y += 1
    if pera_y >= 270:
        pera_y = 270
        en_el_suelo = True
    caja_x -= 6
    if caja_x < -50:
        caja_x = random.randint(800, 1100)
        puntos += 1
    if 110 < caja_x < 190 and pera_y > 220:
        vidas -= 1
        sonido_golpe.play()
        caja_x = 900
        if vidas <= 0:
            jugando = False
    moneda_x -= 6
    if moneda_x < -30:
        moneda_x = random.randint(800, 1100)
        moneda_y = random.choice([150, 180, 210])
    if 110 < moneda_x < 190 and moneda_y - 60 < pera_y < moneda_y + 30:
        puntos += 5
        sonido_moneda.play()
        moneda_x = random.randint(800, 1100)
    gorrion_x -= 5
    gorrion_y = 140 + abs((gorrion_x % 160) - 80)
    if 795 < gorrion_x <= 800:
        sonido_gorrion.play()
    if gorrion_x < -50:
        gorrion_x = random.randint(1000, 1400)
    if abs(gorrion_x - caja_x) < 300:
        gorrion_x = caja_x + 350
    if 110 < gorrion_x < 190 and gorrion_y - 50 < pera_y < gorrion_y + 50:
        vidas -= 1
        gorrion_x = 1200
        if vidas <= 0:
            jugando = False
    pantalla.fill((135, 206, 235))
    pygame.draw.rect(pantalla, (90, 180, 90), (0, 330, 800, 70))
    pygame.draw.ellipse(pantalla, (170, 220, 80), (115, pera_y, 70, 80))
    pygame.draw.ellipse(pantalla, (190, 230, 100), (128, pera_y - 35, 44, 60))
    pygame.draw.rect(pantalla, (160, 100, 50), (caja_x, 285, 45, 45))
    for tx in [300, 550, 720]:
        pygame.draw.rect(pantalla, (120, 80, 40), (tx, 260, 18, 70))
        pygame.draw.circle(pantalla, (50, 160, 60), (tx + 9, 230), 45)
        pygame.draw.circle(pantalla, (170, 220, 80), (tx - 15, 225), 8)
        pygame.draw.circle(pantalla, (170, 220, 80), (tx + 30, 245), 8)
        pygame.draw.circle(pantalla, (170, 220, 80), (tx + 5, 205), 8)
    pygame.draw.rect(pantalla, (240, 220, 180), (caja_x + 8, 305, 30, 25))
    pygame.draw.ellipse(pantalla, (200, 60, 50), (caja_x - 5, 272, 55, 40))
    pygame.draw.circle(pantalla, (255, 255, 255), (caja_x + 12, 288), 7)
    pygame.draw.circle(pantalla, (255, 255, 255), (caja_x + 33, 288), 7)
    pygame.draw.circle(pantalla, (0, 0, 0), (caja_x + 15, 310), 4)
    pygame.draw.circle(pantalla, (0, 0, 0), (caja_x + 30, 310), 4)
    pygame.draw.circle(pantalla, (0, 0, 0), (140, pera_y + 5), 5)
    pygame.draw.circle(pantalla, (0, 0, 0), (160, pera_y + 5), 5)
    pygame.draw.arc(pantalla, (0, 0, 0), (138, pera_y + 8, 24, 18), 3.4, 6.0, 3)
    pygame.draw.rect(pantalla, (120, 80, 40), (147, pera_y - 38, 6, 20))
    pygame.draw.ellipse(pantalla, (50, 160, 60), (153, pera_y - 42, 28, 14))
    pygame.draw.circle(pantalla, (255, 200, 0), (moneda_x, moneda_y), 16)
    pygame.draw.circle(pantalla, (255, 240, 120), (moneda_x, moneda_y), 10)
    pygame.draw.ellipse(pantalla, (150, 100, 60), (gorrion_x, gorrion_y, 55, 35))
    pygame.draw.circle(pantalla, (180, 130, 80), (gorrion_x + 8, gorrion_y + 8), 14)
    pygame.draw.polygon(pantalla, (255, 150, 0), [(gorrion_x - 8, gorrion_y + 10), (gorrion_x + 6, gorrion_y + 4), (gorrion_x + 6, gorrion_y + 16)])
    pygame.draw.circle(pantalla, (0, 0, 0), (gorrion_x + 5, gorrion_y + 5), 3)
    for i in range(vidas):
        pygame.draw.circle(pantalla, (255, 0, 80), (30 + i * 38, 30), 13)
    pygame.display.flip()
    reloj.tick(60)
pantalla.fill((50, 50, 80))
texto = fuente.render("Perdiste! Puntos: " + str(puntos), True, (255, 255, 255))
pantalla.blit(texto, (250, 180))
sello = fuente.render("A.A.M.S creador", True, (255, 220, 0))
pantalla.blit(sello, (320, 230))
pygame.display.flip()
pygame.time.wait(3000)
print("Perdiste! Puntos:", puntos)
pygame.quit()
