
C_CYAN = (0, 255, 255)
C_DARK = (15, 10, 35)
C_DARK_RED = (40, 0, 10)
C_PINK = (255, 0, 200)
C_RED = (255, 80, 60)
C_WHITE = (255, 255, 255)

# E

END_WIN_TITLE = 'SYSTEM HACKED!'
END_WIN_SUB = 'Access granted'
END_LOSE_TITLE = 'YOU GOT HACKED'
END_LOSE_SUB = 'Access denied'
END_BACK = 'Press ENTER to return to menu'

ENEMY_ANIM_FRAMES = 4
ENEMY_ANIM_MS = 50
ENEMY_FRAME = (96, 96)
ENEMY_SIZE = (96, 96)
ENEMY_START = (100, 28)
ENEMY_SPEED = 2
ENEMY_DROP_MIN = 1500 #seconds
ENEMY_DROP_MAX = 3000 #seconds
ENEMY_CHIP_CHANCE = 0.6


ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 0.1,
    'Level1Bg2': 0.2,
    'Level1Bg3': 0.4,
    'Level1Bg4': 0.6,
    'Level1Bg5': 0.8,
    'Level1Bg6': 1.0,
    'Level1Bg7': 1.5,
    'Level1Bg8': 2.0,
    'Level2Bg0': 0,
    'Level2Bg1': 1,
    'Level2Bg2': 2,
    'Level2Bg3': 3,
    'Level2Bg4': 4,
    'Player1': 3,
}


# G
GOAL_CHIPS = 3

# I
ITEM_CHIP = 'Icon1'
ITEM_WRONG = 'IconWrong2'
ITEM_SPEED_MIN = 1.5
ITEM_SPEED_MAX = 3.0

ITEM_KIND = {
    ITEM_CHIP: 'chip',
    ITEM_WRONG: 'wrong',
}

ITEM_SIZE = (16, 16)

# L
LEVEL_BG_COUNT = {
    'Level1Bg': 9,
    'Level2Bg': 8,
}

# M
MAX_ITEMS_ON_SCREEN = 3

MENU_OPTION = ('NEW GAME',
               'SCORE',
               'EXIT')

MENU_CONTROLS = ('LEFT / RIGHT  -  Move',
                 'UP / DOWN  -  Choose   |   ENTER  -  Select')


# P
PLAYER_ANIM_FRAMES = 8
PLAYER_ANIM_MS = 90
PLAYER_IDLE_FRAME = 0
PLAYER_FACES_RIGHT = True

PLAYER_FRAME = (48, 48)
PLAYER_HEALTH = 3
PLAYER_HITBOX_SHRINK = 4
PLAYER_START = (264, 272)
PLAYER_SPEED = 3


# T
TIMEOUT_STEP = 100  # 100ms

TIMEOUT_LEVEL = 10000  # 10s

TUTORIAL_SECONDS = 5
TUTORIAL_TITLE = 'HOW TO PLAY'
TUTORIAL_CATCH = 'CATCH'
TUTORIAL_AVOID = 'AVOID'
TUTORIAL_SKIP = 'ENTER  -  Skip'
TUTORIAL_LINES = ('LEFT / RIGHT  -  Move',
                  'Collect 10 chips to hack the system',
                  'Wrong icons cost 1 health (3 max)')

# W
WIN_WIDTH = 576
WIN_HEIGHT = 324