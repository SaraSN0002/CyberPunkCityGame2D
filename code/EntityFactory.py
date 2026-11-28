from code.Background import Background
from code.Const import LEVEL_BG_COUNT
from code.Const import WIN_WIDTH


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

        return entity_list