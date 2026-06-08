"""Facial expression system for Mochi."""
import bpy


def set_expression(expression: str = "happy"):
    """Adjust eye objects to create different expressions."""
    eye_l = bpy.data.objects.get("Mochi_Eye_L")
    eye_r = bpy.data.objects.get("Mochi_Eye_R")

    if not eye_l or not eye_r:
        print("Eyes not found. Run build_eyes() first.")
        return

    expressions = {
        "happy": {
            "scale": (1.0, 0.4, 0.8),
            "z_offset": 0.0,
        },
        "calm": {
            "scale": (1.0, 0.3, 0.9),
            "z_offset": 0.0,
        },
        "sleepy": {
            "scale": (1.0, 0.15, 0.5),
            "z_offset": -0.05,
        },
        "surprised": {
            "scale": (1.2, 0.5, 1.2),
            "z_offset": 0.05,
        },
        "pout": {
            "scale": (1.0, 0.4, 0.9),
            "z_offset": 0.0,
        },
    }

    config = expressions.get(expression, expressions["happy"])
    for eye in [eye_l, eye_r]:
        eye.scale = config["scale"]
        eye.location.z = 0.35 + config["z_offset"]

    # Pout: tilt eyes slightly inward
    if expression == "pout":
        eye_l.rotation_z = 0.15
        eye_r.rotation_z = -0.15
    else:
        eye_l.rotation_z = 0.0
        eye_r.rotation_z = 0.0

    print(f"Expression set to: {expression}")


def list_expressions():
    """Return list of available expressions."""
    return ["happy", "calm", "sleepy", "surprised", "pout"]
