"""Generate or apply a pose to an armature in the scene."""
import bpy


def set_pose():
    """Set a simple T-pose or A-pose for the character armature."""
    armature = bpy.data.objects.get("Armature")
    if not armature:
        print("No armature found in scene.")
        return

    bpy.context.view_layer.objects.active = armature
    bpy.ops.object.mode_set(mode="POSE")

    # Example: reset all pose bones to rest position
    for bone in armature.pose.bones:
        bone.rotation_quaternion = (1, 0, 0, 0)
        bone.location = (0, 0, 0)

    bpy.ops.object.mode_set(mode="OBJECT")
    print("Pose applied.")


if __name__ == "__main__":
    set_pose()
