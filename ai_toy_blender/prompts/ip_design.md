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
