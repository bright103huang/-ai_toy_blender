"""Export selected mesh objects to STL format."""
import bpy
import os


def export_stl(output_path: str = "outputs/model.stl"):
    """Export all mesh objects in the scene to an STL file."""
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Select all mesh objects
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.object.select_by_type(type="MESH")

    # Export
    bpy.ops.export_mesh.stl(
        filepath=output_path,
        use_selection=True,
        ascii=False,
    )
    print(f"Exported to {output_path}")


if __name__ == "__main__":
    export_stl()
