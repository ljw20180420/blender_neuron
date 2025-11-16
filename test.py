import bpy
from mathutils import Vector
from typing import Literal


def create_cube_array(
    num: int,
    spacing: float,
    size: float,
    pos: tuple,
    direction: Literal["x", "y", "z"],
    name: str,
):
    direction_start = -(num - 1) / 2 * spacing
    for i in range(num):
        offset = direction_start + i * spacing
        if direction == "x":
            pos_i = (offset, pos[1], pos[2])
        elif direction == "y":
            pos_i = (pos[0], offset, pos[2])
        elif direction == "z":
            pos_i = (pos[0], pos[1], offset)


        bpy.ops.mesh.primitive_cube_add(location=pos_i, scale=(size, size, size))
        cude = bpy.context.active_object
        cude.name = f"{name}_{i}"
        cude.data.name = f"{name}_{i}"


for obj in bpy.data.objects[:]:
    if obj.type == "MESH":
        bpy.data.objects.remove(obj)
for mesh in bpy.data.meshes[:]:
    bpy.data.meshes.remove(mesh)

create_cube_array(num=3, spacing=1.0, size=0.25, pos=(0, 0, 0), direction="x", name="layer_0")
