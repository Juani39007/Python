# SpaceInvaders_PyGame

## Gameplay

![Gameplay del juego](docs/gameplay.gif)

[Ver el vídeo completo](docs/gameplay.mp4)

## 1. Background de juego

**Explicación:** en vez de pintar el fondo de negro, se carga una imagen del espacio del pack de Kenney (`purple.png`) y se dibuja en cada fotograma con `screen.blit()`.

## 2. Player dispara y destruye meteorito nos da puntos extras

**Explicación:** se ha creado la clase `Bullet` para las balas, el jugador 1 dispara con ESPACIO y el jugador 2 con F, si una bala toca un meteorito se borran los dos y se suman 5 puntos extra.

## 3. Sonidos: Disparo, explosión meteorito, Daño

**Explicación:** se cargan tres sonidos con `pygame.mixer.Sound`, suena un láser al disparar, una explosión al destruir un meteorito y un sonido de daño al perder una vida.

## 4. Meteoritos que giran y colisiones precisas

**Explicación:** cada meteorito gira un poco en cada fotograma con `pygame.transform.rotate()`, y los choques se hacen con máscaras (`pygame.sprite.collide_mask`), que miran los píxeles reales de la imagen y no el rectángulo, así las esquinas transparentes no cuentan.

## 5. Meteoritos que se parten

**Explicación:** al destruir un meteorito grande, el método `split()` lo rompe en dos trozos más pequeños, uno sale hacia la izquierda y otro hacia la derecha, los trozos pequeños ya no se parten.

## 6. Naves enemigas que disparan

**Explicación:** se ha creado la clase `Enemy`, las naves bajan despacio rebotando en los bordes y disparan hacia abajo cada 1,5 segundos, si su láser o la nave tocan al jugador pierde una vida, y destruirlas da 10 puntos.

## 7. Fondo en movimiento

**Explicación:** el fondo baja 1 píxel en cada fotograma y se dibuja dos veces, una encima de la otra, para que no quede hueco arriba, cuando ha bajado toda su altura vuelve a empezar y parece que no se acaba nunca.
