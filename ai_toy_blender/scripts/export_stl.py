"""Export mesh objects to binary STL using direct mesh data."""
import bpy
import os
import struct


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_OUTPUT = os.path.join(PROJECT_DIR, "outputs", "mochi.stl")


def _get_export_meshes():
    """Get evaluated mesh copies (modifiers applied) for all visible mesh objects."""
    meshes = []
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for obj in bpy.data.objects:
        if obj.type == "MESH" and obj.visible_get():
            eval_obj = obj.evaluated_get(depsgraph)
            mesh = eval_obj.to_mesh()
            mesh.transform(obj.matrix_world)
            mesh.calc_loop_triangles()
            if len(mesh.loop_triangles) > 0:
                meshes.append(mesh)
    return meshes


def _write_binary_stl(filepath, meshes):
    """Write mesh data to binary STL file."""
    total_tris = sum(len(m.loop_triangles) for m in meshes)

    with open(filepath, "wb") as f:
        header = b"Blender AI Toy - Mochi\x00"
        f.write(header.ljust(80, b"\x00"))
        f.write(struct.pack("<I", total_tris))

        for mesh in meshes:
            for tri in mesh.loop_triangles:
                verts = [mesh.vertices[vi].co for vi in tri.vertices]
                v0, v1, v2 = verts
                normal = (v1 - v0).cross(v2 - v0)
                try:
                    normal.normalize()
                except:
                    normal = (0.0, 0.0, 1.0)

                f.write(struct.pack("<fff", normal.x, normal.y, normal.z))
                for v in verts:
                    f.write(struct.pack("<fff", v.x, v.y, v.z))
                f.write(struct.pack("<H", 0))

    return total_tris


def export_stl(output_path: str = None):
    """Export all visible mesh objects to binary STL. Modifiers applied automatically."""
    if output_path is None:
        output_path = DEFAULT_OUTPUT

    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    meshes = _get_export_meshes()
    if not meshes:
        print("No mesh objects to export.")
        return None

    total_tris = _write_binary_stl(output_path, meshes)

    print(f"Exported {total_tris} triangles to {output_path}")
    return output_path


if __name__ == "__main__":
    export_stl()
