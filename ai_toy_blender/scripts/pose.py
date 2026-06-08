"""Pose library for Mochi character."""
import bpy
import math


def apply_pose(pose: str = "sit"):
    """Adjust limb positions for different poses."""
    _clear_pose()

    if pose == "sit":
        _pose_sit()
    elif pose == "stand":
        _pose_stand()
    elif pose == "reach":
        _pose_reach()
    elif pose == "curl":
        _pose_curl()
    else:
        print(f"Unknown pose: {pose}. Using sit.")
        _pose_sit()

    print(f"Pose set to: {pose}")


def _clear_pose():
    """Reset all limb positions to neutral."""
    for name in ["Mochi_Arm_L", "Mochi_Arm_R", "Mochi_Leg_L", "Mochi_Leg_R"]:
        obj = bpy.data.objects.get(name)
        if obj:
            obj.location = (0, 0, 0)
            obj.rotation_euler = (0, 0, 0)


def _pose_sit():
    """Sitting pose: legs forward, arms resting."""
    leg_l = bpy.data.objects.get("Mochi_Leg_L")
    leg_r = bpy.data.objects.get("Mochi_Leg_R")
    arm_l = bpy.data.objects.get("Mochi_Arm_L")
    arm_r = bpy.data.objects.get("Mochi_Arm_R")

    if leg_l:
        leg_l.location = (-0.25, 0.35, -0.7)
    if leg_r:
        leg_r.location = (0.25, 0.35, -0.7)
    if arm_l:
        arm_l.location = (-0.55, 0.35, -0.1)
    if arm_r:
        arm_r.location = (0.55, 0.35, -0.1)


def _pose_stand():
    """Standing pose: legs below body, arms at sides."""
    leg_l = bpy.data.objects.get("Mochi_Leg_L")
    leg_r = bpy.data.objects.get("Mochi_Leg_R")
    arm_l = bpy.data.objects.get("Mochi_Arm_L")
    arm_r = bpy.data.objects.get("Mochi_Arm_R")

    if leg_l:
        leg_l.location = (-0.25, 0.0, -0.9)
    if leg_r:
        leg_r.location = (0.25, 0.0, -0.9)
    if arm_l:
        arm_l.location = (-0.55, 0.0, -0.1)
    if arm_r:
        arm_r.location = (0.55, 0.0, -0.1)


def _pose_reach():
    """Reaching pose: one arm forward."""
    leg_l = bpy.data.objects.get("Mochi_Leg_L")
    leg_r = bpy.data.objects.get("Mochi_Leg_R")
    arm_l = bpy.data.objects.get("Mochi_Arm_L")
    arm_r = bpy.data.objects.get("Mochi_Arm_R")

    if leg_l:
        leg_l.location = (-0.25, 0.2, -0.7)
    if leg_r:
        leg_r.location = (0.25, 0.2, -0.7)
    if arm_l:
        arm_l.location = (-0.45, 0.6, 0.1)
    if arm_r:
        arm_r.location = (0.65, 0.2, -0.1)


def _pose_curl():
    """Curled pose: tucking in."""
    leg_l = bpy.data.objects.get("Mochi_Leg_L")
    leg_r = bpy.data.objects.get("Mochi_Leg_R")
    arm_l = bpy.data.objects.get("Mochi_Arm_L")
    arm_r = bpy.data.objects.get("Mochi_Arm_R")

    if leg_l:
        leg_l.location = (-0.2, 0.0, -0.5)
    if leg_r:
        leg_r.location = (0.2, 0.0, -0.5)
    if arm_l:
        arm_l.location = (-0.45, 0.1, 0.0)
    if arm_r:
        arm_r.location = (0.45, 0.1, 0.0)
