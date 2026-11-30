from code.Background import Background
from code.Const import LEVEL_BG_COUNT, PLAYER_START, ENEMY_START
from code.Const import WIN_WIDTH
from code.Enemy import Enemy
from code.Item import Item
from code.Player import Player


class EntityFactory:
    @staticmethod
    def get_entity(entity_name, position=(0, 0)):
        entity_list = []

        match entity_name:
            case 'Level1Bg' | 'Level2Bg':
                for i in range(LEVEL_BG_COUNT[entity_name]):
                    layer_name = entity_name + str(i)
                    entity_list.append(Background(layer_name, (0, 0)))
                    entity_list.append(
                        Background(layer_name, (WIN_WIDTH, 0)))
            case 'Player1':
                entity_list.append(Player('Player1', PLAYER_START))

            case 'Icon1' | 'IconWrong2':
                entity_list.append(Item(entity_name, position))
            case 'Enemy1':
                entity_list.append(Enemy('Enemy1', ENEMY_START))

        return entity_list