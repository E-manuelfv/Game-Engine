from ursina import *

app = Ursina()

class Voxel(Button):
    def __init__(self, position = (0, 0, 0), **kwargs):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,   
            texture='white_cube',
            color=color.color(0, 0, random.uniform(0.9, 1)),
            highlight_color=color.color(0, 0.5, 1),
            **kwargs
        )
    
    def input(self, key):
        if self.hovered:
            if key == 'right mouse down':
                destroy(self)
            elif key == 'left mouse down':
                Voxel(position=self.position + mouse.normal)

# Criar alguns blocos iniciais
for z in range(10):
    for x in range(10):
        Voxel(position=(x, 0, z))


# Controle de câmera livre
player = EditorCamera()

app.run()