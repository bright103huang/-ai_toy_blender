"""Export mesh objects to STL format."""
import bpy
import os


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_OUTPUT = os.path.join(PROJECT_DIR, "outputs", "mochi.stl")


def prepare_for_export():
    """Apply all modifiers before export."""
    for obj in bpy.data.objects:
        if obj.type == "MESH":
            bpy.context.view_layer.objects.active = obj
            for modifier in obj.modifiers:
                bpy.ops.object.modifier_apply(modifier=modifier.name)


def export_stl(output_path: str = None):
    """Export all mesh objects to STL. Prepares modifiers first."""
    if output_path is None:
        output_path = DEFAULT_OUTPUT

    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.object.select_by_type(type="MESH")

    # Apply modifiers for clean export
    prepare_for_export()

    bpy.ops.export_mesh.stl(
        filepath=output_path,
        use_selection=True,
        ascii=False,
    )
    print(f"Exported to {output_path}")
    return output_path


if __name__ == "__main__":
    export_stl()
