"""Mochi character modeling functions for Blender."""
import bpy
import math


def clear_scene():
    """Remove all mesh objects from scene."""
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.object.select_by_type(type="MESH")
    bpy.ops.object.delete()


def build_body(scale: float = 1.0):
    """Create Mochi's main body — a stretched ellipsoid."""
    # Main body: scaled UV sphere for smooth organic shape
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.8, location=(0, 0, 0))
    body = bpy.context.active_object
    body.name = "Mochi_Body"
    body.scale = (0.9 * scale, 0.7 * scale, 1.0 * scale)
    # Add subdivision for smoothness
    bpy.ops.object.modifier_add(type="SUBSURF")
    body.modifiers["Subdivision"].levels = 2
    body.modifiers["Subdivision"].render_levels = 2
    bpy.ops.object.shade_smooth()
    return body


def build_eyes(expression: str = "happy"):
    """Create Mochi's eyes. Expression determines shape/size."""
    eye_radius = 0.15
    eye_z = 0.35
    eye_y = 0.55  # Z offset for face position

    for side, x_offset in [("L", -0.25), ("R", 0.25)]:
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=eye_radius, location=(x_offset, eye_y, eye_z)
        )
        eye = bpy.context.active_object
        eye.name = f"Mochi_Eye_{side}"
        # Flatten to make more pupil-like
        eye.scale = (1.0, 0.3, 1.0)
        bpy.ops.object.shade_smooth()

    return bpy.data.objects.get("Mochi_Eye_L"), bpy.data.objects.get("Mochi_Eye_R")


def build_limbs(pose: str = "sit"):
    """Create Mochi's small stubby limbs."""
    if pose == "sit":
        # Legs: two small spheres at bottom, slightly forward
        for side, x_offset in [("L", -0.25), ("R", 0.25)]:
            bpy.ops.mesh.primitive_uv_sphere_add(
                radius=0.15, location=(x_offset, 0.2, -0.7)
            )
            leg = bpy.context.active_object
            leg.name = f"Mochi_Leg_{side}"
            leg.scale = (1.0, 0.8, 0.6)
            bpy.ops.object.shade_smooth()

        # Arms: two small spheres on sides
        for side, x_offset in [("L", -0.55), ("R", 0.55)]:
            bpy.ops.mesh.primitive_uv_sphere_add(
                radius=0.1, location=(x_offset, 0.3, -0.1)
            )
            arm = bpy.context.active_object
            arm.name = f"Mochi_Arm_{side}"
            bpy.ops.object.shade_smooth()


def build_blush():
    """Create pink blush circles on cheeks."""
    for side, x_offset in [("L", -0.28), ("R", 0.28)]:
        bpy.ops.mesh.primitive_circle_add(
            fill_type="NGON", radius=0.08, location=(x_offset, 0.52, 0.15)
        )
        blush = bpy.context.active_object
        blush.name = f"Mochi_Blush_{side}"
        bpy.ops.object.shade_smooth()


def create_mochi(expression: str = "happy", pose: str = "sit"):
    """Full Mochi character generation."""
    clear_scene()
    body = build_body()
    build_eyes(expression)
    build_limbs(pose)
    build_blush()
    print(f"Mochi created: expression={expression}, pose={pose}")
    return body
