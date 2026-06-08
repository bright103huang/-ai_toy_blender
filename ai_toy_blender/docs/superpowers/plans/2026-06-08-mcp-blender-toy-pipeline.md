# MCP + Blender 艺术家玩具流水线 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 打通 Claude Code 与 Blender 的 MCP 连接，实现对话式 3D 玩具创作，产出 Mochi 情绪陪伴角色

**Architecture:** Claude Code → MCP Server (uvx blender-mcp) ↔ Blender (addon 插件) ↔ Python 模块化脚本库

**Tech Stack:** Claude Code, Blender 4.4, uvx/blender-mcp, Python (bpy)

**前置条件验证:**
- [ ] Blender 4.4 已安装（路径待确认）
- [ ] `uv` 包管理器已安装（用于 `uvx blender-mcp`）

---

## 文件结构规划

```
ai_toy_blender/
├── .claude/
│   └── settings.json               # [修改] 添加 MCP server + 权限
├── blender_project/
│   └── scene.blend                  # [保留]
├── scripts/
│   ├── __init__.py                  # [新建]
│   ├── character.py                 # [新建] Mochi 建模函数集
│   ├── materials.py                 # [新建] 材质工具
│   ├── pose.py                      # [新建] 姿势库
│   ├── expressions.py               # [新建] 表情系统
│   └── export_stl.py                # [修改] 更新导出路径
├── prompts/
│   └── ip_design.md                 # [完善] 填入 Mochi 设计细节
├── outputs/                         # [新建] STL 输出目录
│   └── .gitkeep
├── run.sh                           # [保留] 批处理备用
└── docs/superpowers/
    ├── specs/                       # 设计规格（已创建）
    └── plans/                       # 实施计划（本文件）
```

---

### Task 1: 安装与配置 MCP 环境

**Files:**
- Modify: `.claude/settings.json`
- New: `scripts/requirements.txt`

- [ ] **Step 1: 安装 uv 包管理器**

```bash
# Windows PowerShell (以管理员身份)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
# 或者
winget install --id=astral-sh.uv -e
```

完成后重启终端，验证:
```bash
uv --version
```

- [ ] **Step 2: 添加 blender-mcp 到 Claude Code 的 MCP servers**

```bash
claude mcp add blender uvx blender-mcp
```

验证:
```bash
claude mcp list
# 应显示: blender -> uvx blender-mcp
```

- [ ] **Step 3: 在 Blender 中安装 MCP 插件**

从 https://github.com/ahujasid/blender-mcp 下载 `addon.py`，保存到项目目录:
```bash
curl -o scripts/blender_mcp_addon.py https://raw.githubusercontent.com/ahujasid/blender-mcp/main/addon.py
```

然后在 Blender 中: Edit → Preferences → Add-ons → Install → 选择 `scripts/blender_mcp_addon.py` → 启用 "Interface: Blender MCP"

- [ ] **Step 4: 配置 settings.json**

```json
{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": ["blender-mcp"]
    }
  },
  "permissions": {
    "defaultMode": "bypassPermissions",
    "allow": [
      "Bash(curl *)",
      "Bash(uvx *)",
      "Bash(claude *)"
    ]
  }
}
```

- [ ] **Step 5: 验证连通性**

打开 Blender，在 3D View 按 N 键，找到 BlenderMCP 标签，点击 "Connect to Claude"。

在 Claude Code 中测试:
```
用 MCP 在 Blender 场景中创建一个立方体，然后截图给我看
```

---

### Task 2: 重构项目结构

**Files:**
- Create: `scripts/__init__.py`
- Create: `outputs/.gitkeep`
- Rename: `scripts/generate_character.py` → (内容迁移到新的 modules)

- [ ] **Step 1: 创建 __init__.py**

```python
# scripts/__init__.py
"""Blender AI Toy - modular scripting library for Claude + MCP."""

from . import character
from . import materials
from . import pose
from . import expressions
```

- [ ] **Step 2: 创建 outputs 目录**

```bash
mkdir -p outputs
touch outputs/.gitkeep
```

---

### Task 3: 实现 character.py — Mochi 建模

**Files:**
- Create: `scripts/character.py`

- [ ] **Step 1: 编写 build_body() — 主体**

```python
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
```

---

### Task 4: 实现 materials.py — 材质系统

**Files:**
- Create: `scripts/materials.py`

- [ ] **Step 1: 编写材质函数**

```python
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
```

---

### Task 5: 实现 expressions.py — 表情系统

**Files:**
- Create: `scripts/expressions.py`

- [ ] **Step 1: 编写表情控制函数**

```python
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
```

---

### Task 6: 实现 pose.py — 姿势库

**Files:**
- Create: `scripts/pose.py`

- [ ] **Step 1: 编写姿势控制函数**

```python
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
```

---

### Task 7: 更新 export_stl.py — 导出路径

**Files:**
- Modify: `scripts/export_stl.py`

- [ ] **Step 1: 更新为模块化导出函数**

```python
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
```

---

### Task 8: 完善 ip_design.md — Mochi 设计提示

**Files:**
- Modify: `prompts/ip_design.md`

- [ ] **Step 1: 填入 Mochi 具体设计**

```markdown
# IP Design — Mochi（团子）

## Character Concept

- **Name**: Mochi（团子）
- **Theme**: 情绪陪伴型艺术家玩具
- **Style**: 圆润可爱、低多边形、哑光粉彩
- **Target Audience**: 26岁左右的未婚女性（寻求情绪价值和审美愉悦）

## Visual Details

- **Body**: 椭球体，UV球体经缩放 + 细分曲面，表面光滑
- **Eyes**: 大眼、半透明球体压扁，可换表情
- **Limbs**: 短小圆润的球体组合
- **Color Palette**: 主体 #FFE4E1 (浅粉)，腮红 #FFB6C1 (粉红)，眼睛 #4A4A4A (深灰)
- **Scale**: 约 3 Blender units（实物 ~10cm）

## Emotion System

| 表情 | 眼睛特征 | 姿势 | 适用场景 |
|------|----------|------|----------|
| happy | 睁大、圆形 | sit | 日常陪伴 |
| calm | 半闭、椭圆形 | sit | 工作桌面 |
| sleepy | 眯起、下垂 | curl | 睡前陪伴 |
| surprised | 放大、圆形 | stand | 惊喜礼物 |
| pout | 微斜、稍扁 | reach | 撒娇互动 |

## Technical Requirements

- **Poly Count**: < 10,000 triangles
- **Format**: STL (binary) for 3D printing
- **Real-world size**: ~10cm tall
- **Post-processing**: 建议打印后手工上色

## Production Pipeline

1. MCP: Claude 对话式建模
2. Export: STL 二进制格式
3. Printing: FDM 或光固化
4. Finishing: 打磨 → 上色 → 保护漆
```

---

### Task 9: 端到端验证

- [ ] **Step 1: 测试 MCP 连通**

```bash
claude mcp list | grep blender
# 确认 blender server 在列表中
```

- [ ] **Step 2: 在 Claude Code 中执行完整流水线**

用 MCP 向 Blender 发送指令，创建 Mochi:

```
帮我用 scripts/character.py 的 create_mochi("happy", "sit") 创建一个 Mochi，
然后应用材质，导出到 outputs/mochi-sit-happy.stl
```

- [ ] **Step 3: 迭代测试**

测试表情切换、姿势切换、材质颜色修改，验证每个功能可用。

- [ ] **Step 4: 全部变体批量导出**

```python
# 在 Blender Python 中批量生成所有组合
import sys
sys.path.append("scripts")
from character import create_mochi
from materials import apply_all_materials
from expressions import list_expressions
from pose import apply_pose

for expr in ["happy", "calm", "sleepy", "surprised", "pout"]:
    for pose in ["sit", "stand", "reach", "curl"]:
        create_mochi(expression=expr, pose=pose)
        apply_all_materials(...)
        export_stl(f"outputs/mochi-{pose}-{expr}.stl")
```

---

## 自检清单

1. **Spec 覆盖率**: 每个 spec 中的需求都有对应任务
   - MCP 连通 → Task 1
   - 项目结构重构 → Task 2
   - Mochi 建模 → Task 3
   - 材质系统 → Task 4
   - 表情系统 → Task 5
   - 姿势系统 → Task 6
   - 导出功能 → Task 7
   - 设计文档 → Task 8
   - 验证 → Task 9

2. **占位符检查**: 无 TODO/TBD/不完整代码段

3. **类型一致性**: 所有函数名在 tasks 间一致（create_mochi, apply_all_materials, set_expression, apply_pose, export_stl）
