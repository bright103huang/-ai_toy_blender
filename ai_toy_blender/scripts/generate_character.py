"""Generate a 3D character in Blender."""
import bpy


def create_character():
    """Create a basic character mesh."""
    # Clear existing mesh objects
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.object.select_by_type(type="MESH")
    bpy.ops.object.delete()

    # Create a simple character: body + head + arms + legs
    # Body
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    body = bpy.context.active_object
    body.scale = (0.8, 0.4, 0.6)

    # Head
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=0.3, location=(0, 0, 0.8)
    )

    # Arms
    bpy.ops.mesh.primitive_cube_add(size=0.5, location=(-0.7, 0, 0.2))
    bpy.ops.mesh.primitive_cube_add(size=0.5, location=(0.7, 0, 0.2))

    # Legs
    bpy.ops.mesh.primitive_cube_add(size=0.5, location=(-0.25, 0, -0.5))
    bpy.ops.mesh.primitive_cube_add(size=0.5, location=(0.25, 0, -0.5))

    print("Character created successfully.")


if __name__ == "__main__":
    create_character()
