#!/usr/bin/env bash
# Blender AI Toy - Pipeline Runner
# Usage: ./run.sh [script_name]
#   script_name: "character", "pose", "export", or "all"

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BLEND_FILE="$SCRIPT_DIR/blender_project/scene.blend"

run_blender_script() {
    local script="$1"
    echo "=== Running: $script ==="
    blender "$BLEND_FILE" --background --python "$SCRIPT_DIR/scripts/$script"
    echo "=== Done: $script ==="
    echo
}

case "${1:-all}" in
    character)
        run_blender_script "generate_character.py"
        ;;
    pose)
        run_blender_script "generate_pose.py"
        ;;
    export)
        run_blender_script "export_stl.py"
        ;;
    all)
        run_blender_script "generate_character.py"
        run_blender_script "generate_pose.py"
        run_blender_script "export_stl.py"
        ;;
    *)
        echo "Usage: $0 [character|pose|export|all]"
        exit 1
        ;;
esac
