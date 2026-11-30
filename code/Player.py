import pygame

from code.Const import PLAYER_ANIM_FRAMES
from code.Const import PLAYER_ANIM_MS
from code.Const import PLAYER_FACES_RIGHT
from code.Const import PLAYER_FRAME
from code.Const import PLAYER_HITBOX_SHRINK
from code.Const import PLAYER_IDLE_FRAME
from code.Const import PLAYER_SPEED
from code.Const import WIN_WIDTH
from code.Entity import Entity


class Player(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)

        # CUT EVERY FRAME OF THE SHEET (normal and mirrored)
        frames_normal = []
        frames_mirrored = []

        for i in range(PLAYER_ANIM_FRAMES):
            frame_rect = pygame.Rect(i * PLAYER_FRAME[0], 0,
                                     PLAYER_FRAME[0], PLAYER_FRAME[1])
            frame = self.surf.subsurface(frame_rect)
            frames_normal.append(frame)
            frames_mirrored.append(pygame.transform.flip(frame, True, False))

        if PLAYER_FACES_RIGHT:
            self.frames_right = frames_normal
            self.frames_left = frames_mirrored
        else:
            self.frames_right = frames_mirrored
            self.frames_left = frames_normal

        # HITBOX BASE (body of the idle frame, one per direction)
        idle_right = self.frames_right[PLAYER_IDLE_FRAME]
        idle_left = self.frames_left[PLAYER_IDLE_FRAME]
        self.body_right = idle_right.get_bounding_rect()
        self.body_left = idle_left.get_bounding_rect()

        self.facing = 'right'
        self.frame_index = PLAYER_IDLE_FRAME
        self.last_frame_time = pygame.time.get_ticks()
        self.surf = self.frames_right[self.frame_index]
        self.rect = self.surf.get_rect(left=position[0], top=position[1])
        self.speed = PLAYER_SPEED

    def animate(self, moving):
        if not moving:
            self.frame_index = PLAYER_IDLE_FRAME
        else:
            now = pygame.time.get_ticks()

            if now - self.last_frame_time >= PLAYER_ANIM_MS:
                self.last_frame_time = now
                self.frame_index += 1

                if self.frame_index >= PLAYER_ANIM_FRAMES:
                    self.frame_index = 0

        if self.facing == 'right':
            self.surf = self.frames_right[self.frame_index]
        else:
            self.surf = self.frames_left[self.frame_index]

    def move(self):
        keys = pygame.key.get_pressed()
        moving = False

        if keys[pygame.K_LEFT] and not keys[pygame.K_RIGHT]:
            self.rect.centerx -= self.speed
            self.facing = 'left'
            moving = True

        elif keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
            self.rect.centerx += self.speed
            self.facing = 'right'
            moving = True

        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > WIN_WIDTH:
            self.rect.right = WIN_WIDTH

        self.animate(moving)

    def get_hitbox(self):
        if self.facing == 'right':
            body = self.body_right
        else:
            body = self.body_left

        hitbox = body.move(self.rect.left, self.rect.top)
        hitbox.inflate_ip(-PLAYER_HITBOX_SHRINK, -PLAYER_HITBOX_SHRINK)
        return hitbox