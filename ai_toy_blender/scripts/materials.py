"""Material and color utilities for Mochi."""
import bpy


def create_pastel_material(name: str, base_color: tuple, roughness: float = 0.6):
    """Create a soft pastel material with matte finish."""
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    principled = nodes.get("Principled BSDF")
    if principled:
        principled.inputs["Base Color"].default_value = base_color
        principled.inputs["Roughness"].default_value = roughness
        principled.inputs["Subsurface"].default_value = 0.1
        principled.inputs["Subsurface Color"].default_value = (
            base_color[0] * 0.8,
            base_color[1] * 0.8,
            base_color[2] * 0.8,
            1.0,
        )
    return mat


def apply_body_material(obj):
    """Apply soft pink body material to object."""
    color = (1.0, 0.894, 0.882, 1.0)  # #FFE4E1
    mat = create_pastel_material("Mochi_Body_Mat", color)
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)


def apply_eye_material(obj):
    """Apply dark glossy eye material."""
    mat = bpy.data.materials.new(name="Mochi_Eye_Mat")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    principled = nodes.get("Principled BSDF")
    if principled:
        principled.inputs["Base Color"].default_value = (0.29, 0.29, 0.29, 1.0)
        principled.inputs["Roughness"].default_value = 0.1
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)


def apply_blush_material(obj):
    """Apply pink blush material."""
    color = (1.0, 0.714, 0.757, 1.0)  # #FFB6C1
    mat = create_pastel_material("Mochi_Blush_Mat", color, roughness=0.8)
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)


def apply_all_materials(body, eyes, blush_objects):
    """Apply all materials to Mochi parts."""
    apply_body_material(body)
    for eye in eyes:
        if eye:
            apply_eye_material(eye)
    for blush in blush_objects:
        if blush:
            apply_blush_material(blush)
