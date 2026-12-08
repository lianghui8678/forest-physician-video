# 三张视频号封面

## 默认交付

三张独立成图，每张1080×1440的JPG和PNG，另给三图并排预览与ZIP。3:4是本系列已采用的设计比例，不声称是平台所有发布入口唯一规定；发布时预览具体入口的裁切。

图内主标题来自本期首句或主题，通常分成两行大字。下集须显眼标“下集”，不沿用参考图里的“上集”。可以保留相同主标题，通过上／下集和副标题区分内容，形成系列感。

三个构图应真的不同：

1. **骨骼冲击**：大骨模型或骨小梁切面在前景，郎中在侧后方，清楚的骨形占下半画面较大面积。
2. **郎中持骨**：居中或偏置的人像，双手自然支撑模型及底座，脸与骨头均清楚。
3. **庭院讲骨**：人物与模型左右分布，木案、绿植和廊下空间增加深度，保持手机缩略图中的脸和骨头足够大。

柔和绿植散景、暖象牙毛笔标题、金黄短副标题、朱红底的“下集”标识是本期延续方式。可以按用户新要求变化，不把固定文案、副标题或模型姿势用于所有主题。

## 提示词骨架

```text
Create ONE finished portrait 3:4 Chinese WeChat Channels video cover, designed for 1080x1440.
Reference: recurring photorealistic elderly woodland-courtyard physician and ivory teaching model only.
[人物身份、茶褐交领袍、柔和庭院绿植散景、自然皮肤发丝、具体构图]
A large clean ivory anatomically plausible femur teaching model, strong recognizable silhouette,
round head, neck and shaft, lattice cutaway, dark wood stand, non-gory physical prop.
Upper third: naturally darker green canopy, very large heavy warm-ivory Chinese brush lettering.
Exact title line 1: “[本期第一行，<=10字]”
Exact title line 2: “[第二行，<=10字]”
Obvious cinnabar-red label, warm-ivory text EXACTLY “[上集或下集]”.
Smaller but legible golden subtitle EXACTLY “[本款短句，<=10字]”.
Keep all text inside safe margins, no overlap on eyes or bone head, excellent phone thumbnail legibility.
No other words, logo, watermark, border, blood, shattered limbs, diagnosis chart or miracle claims.
```

图中文字使用用户原文时必须逐字指定。没有指定标题可以从本期内容提炼，不添加“100%治好”“所有人都有效”等新承诺。标题及副标题的期望清单是记录，不是OCR验收结果。

## 生成、核对、导出

每张独立调用宿主绘图工具。图生成在宿主默认目录时，归档原图并比较SHA256。三张都看：

- “骨、脆、惯、下集”等关键汉字有没有错笔或错词。
- 下集标识能否在缩略图里清楚区分，文字是否贴边或挡脸。
- 脸部、手指、骨模型及底座是否自然，有没有过小导致无法识别。
- 副标题有没有与上集混淆、强行加入不存在于本期的内容。

图片是3:4且文字构图通过后，使用`covers`命令只做等比缩放和JPG/PNG导出，不用程序重画人物或创作性改图。宽高比不合适时先用绘图工具重新构图，不能硬裁掉标题。文字有错，用图像编辑工具只修这一处，并保存新版本。

```text
video_workflow.py covers RUN --briefs RUN/cover-briefs.json
```

只做封面无需原音、ASR或视频渲染。RUN可以是现有项目或独立封面输出目录；脚本会建立covers/source。导出后再次查看preview与单图，检查六张文件尺寸和ZIP CRC。

交付要给三张分别可点开的JPG，PNG可打包；不要只给一张拼图当成“三张封面”。最终提示词及实际工具记录在本期目录，生成工具不等于字体来源识别，若文字由图像模型绘制就如实说明。
