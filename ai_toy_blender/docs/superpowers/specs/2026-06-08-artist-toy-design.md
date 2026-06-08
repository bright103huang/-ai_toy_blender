# Blender AI 艺术家玩具 — 设计规格说明书

## 1. 项目概述

### 1.1 目标
通过 Claude Code + Blender MCP 构建一条**对话式 3D 玩具创作流水线**，能够快速设计、迭代、导出面向 26 岁未婚女性市场的情绪陪伴型艺术家玩具。

### 1.2 核心用户画像
- **年龄**: 26 岁左右，未婚女性
- **需求**: 情绪价值（陪伴感、治愈感、审美愉悦）
- **场景**: 桌面/工位装饰、礼物、收藏
- **消费特征**: 愿意为设计感和情绪共鸣付费，偏好 Pop Mart / 设计师玩具品类

### 1.3 成功标准
- Claude 能通过 MCP 实时操控 Blender 完成角色建模
- 可在对话中迭代修改（调整形状、材质、姿势）
- 最终输出可用于 3D 打印的 STL 文件
- 流程可复现，角色有 IP 延展潜力

---

## 2. 角色设计 — 「Mochi 团子」

### 2.1 概念
**Mochi** — 一个小团子形态的情绪陪伴生物。

> 灵感: 日式团子 (mochi/dango) 的圆润形态 + 拟人化表情 + 极简可爱风格

### 2.2 视觉特征
| 属性 | 规格 |
|------|------|
| 体型 | 椭球体型，圆润无棱角，约 2:1 高宽比 |
| 高度 | 3 Blender units (~10cm 实物) |
| 面部 | 一双大眼（半透明球体），可换表情 |
| 四肢 | 短小的圆柱/球体组合，可替换姿势 |
| 颜色 | 柔和的粉彩系（主体色可选） |
| 表面 | 哑光质感 |

### 2.3 情绪表达方式
- **表情**: 开心、平静、困倦、惊讶、委屈（通过眼睛形状/角度变化）
- **姿势**: 坐姿（默认）、站立、伸手（抱抱）、蜷缩
- **配件**: 可附加小物件（花、帽子、围巾）扩展情绪叙事

### 2.4 初始配色方案
- 主体: #FFE4E1 (浅粉) — 温柔感
- 腮红: #FFB6C1 (粉红) — 可爱感
- 眼睛: #4A4A4A (深灰) + 白色高光 — 有神
- 可选变体: 奶油白、淡紫、薄荷绿

---

## 3. 技术架构

### 3.1 通信方式
```
Claude Code ←→ MCP Server (uvx blender-mcp) ←→ Blender (addon)
                     ↓
              Python 脚本库 (模块化函数)
```

### 3.2 MCP 配置
`.claude/settings.json` 中添加:
```json
{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": ["blender-mcp"]
    }
  }
}
```

### 3.3 Blender 端
- 安装 BlenderMCP 插件 (addon.py)
- 打开 Blender，3D View → 侧栏 → BlenderMCP → Connect to Claude
- 默认端口: 9876

---

## 4. 项目结构

```
ai_toy_blender/
├── .claude/
│   └── settings.json              # MCP server 配置
├── blender_project/
│   └── scene.blend                # Blender 场景文件
├── scripts/
│   ├── __init__.py
│   ├── character.py               # Mochi 建模函数：build_body(), build_eyes()...
│   ├── materials.py               # 材质和颜色工具
│   ├── pose.py                    # 姿势库：sit(), stand(), hug_pose()...
│   ├── expressions.py             # 表情系统：happy(), sleepy(), sad()...
│   └── export_stl.py             # STL 导出（复用）
├── prompts/
│   └── ip_design.md               # 设计提示，供 Claude 参考
├── outputs/                       # STL 导出目录
│   └── .gitkeep
├── docs/
│   └── superpowers/
│       └── specs/                  # 设计规格文档
├── run.sh                         # 批处理备用
```

---

## 5. 模块设计

### 5.1 character.py — 角色建模
```python
# 核心函数 (通过 MCP/Blender Python 调用)
build_body(scale=1.0, color="#FFE4E1")  # 椭球体主体
build_eyes(expression="happy")           # 双眼 + 表情
build_limbs(pose="sit")                  # 四肢
build_blush(color="#FFB6C1")            # 腮红
build_accessory(type="flower")          # 可选配件
```

### 5.2 materials.py — 材质系统
```python
set_pastel_material(obj, base_color, roughness=0.6)  # 哑光粉彩材质
set_eye_material(obj)                                 # 半透明眼珠材质
```

### 5.3 pose.py — 姿势库
```python
apply_pose(pose_name)  # "sit"(默认) | "stand" | "reach" (伸手) | "curl" (蜷缩)
```

### 5.4 expressions.py — 表情系统
```python
set_expression(expr_name)  # "happy" | "calm" | "sleepy" | "surprised" | "pout"
```

### 5.5 export_stl.py — 导出
复用现有脚本，导出路径为 `outputs/mochi-{pose}-{expression}.stl`

---

## 6. 工作流程

### 6.1 对话式创作流程
```
1. 用户: "做一个开心的 Mochi"
2. Claude → MCP: build_body(), set_expression("happy"), apply_pose("sit")
3. Blender: 实时生成，MCP 返回截图
4. 用户: "把它改成淡紫色的，伸手姿势"
5. Claude → MCP: set_pastel_material(body, "#E6E6FA"), apply_pose("reach")
6. Blender: 更新，返回截图
7. 用户: "导出"
8. Claude → MCP: export_stl("outputs/mochi-reach-happy.stl")
```

### 6.2 预设快速生成
通过单一命令批量生成多种变体:
```
build_all_variants()
→ 输出多个 STL: mochi-sit-happy, mochi-stand-calm, mochi-curl-sleepy...
```

---

## 7. 技术约束

| 项目 | 要求 |
|------|------|
| Blender 版本 | 3.0+ (推荐 4.0+) |
| Python | Blender 内置 Python 3.10+ |
| 多边形数量 | < 10,000 三角面（3D 打印友好） |
| 输出格式 | STL (二进制) |
| 模型要求 | 流形、无水密问题、壁厚 > 1mm |
| 颜色 | 通过材质实现（STL 本身不携带颜色，建议后续上色） |

---

## 8. IP 延展规划（未来）

- **变体系列**: 不同颜色/主题的 Mochi（季节限定、节日限定）
- **配件系统**: 可替换帽子、围巾、花朵等
- **场景扩展**: Mochi 的小房子、家具
- **故事背景**: 每个 Mochi 有名字和性格设定
- **盲盒机制**: 系列化设计，符合 Pop Mart 式收藏模式

---

## 9. 验证方式

1. **MCP 连通性**: `claude mcp list` 能看到 blender server
2. **基础建模**: Claude 通过 MCP 在 Blender 中创建一个 Mochi 基础体
3. **表情切换**: 实时切换表情并截图确认
4. **姿势切换**: 实时切换姿势
5. **STL 导出**: 导出并在切片软件中验证可打印性
