# 美术、应景分镜与提示词

## 共用美术与可变内容

固定的是角色和光学语言：白发玉簪老郎中、浅茶褐轻薄交领袍、自然老年面纹、鲜草药点缀、林间庭院、绿植散景、柔和漫射光、淡胶片柔光。每一镜的行为、物件和空间应由文案决定；不是每镜都低头分草药。

夜间睡眠使用木格窗外的蓝调夜色和低亮暖灯，清晨使用窗边淡光；不强行在“熬夜看手机”台词上放白天药案。浓茶、淡茶、清水可通过真实色泽和叶片数量区分，避免刻意发光。现代手机和玻璃窗属于古风情境转译，依用户内容使用，不误称历史复原。

## 景别如何服务内容

| 景别 | 典型作用 | 例子 | 运镜倾向 |
| --- | --- | --- | --- |
| 远 | 建立空间或章节过渡 | 林间庭院，人物在环境中较小 | 极轻推、缓拉 |
| 全 | 交代完整身体与行为 | 廊下散步、站到药案旁 | 轻推或平稳拉远 |
| 中 | 解释、对话与操作 | 郎中与老人吃饭、指向模型 | 约4—6%缓推 |
| 近 | 表情、双手和物件关系 | 看浓茶、放下酒杯、窗边人物 | 轻拉或轻推 |
| 特 | 视觉冲击与关键细节 | 骨小梁切面、淡茶、手背 | 骨模型可约8%推进，按持画时长调整 |

景别是画面实际呈现，不是提示词里写了“24mm”就算远景。看图后若人物仍占满画面，应重新构图或据实改景别记录。长篇各类适当交替，不生硬规定每章相同比例。非骨骼片段不必强插骨模型。

## 普通人物镜头模板

```text
Create ONE brand-new full-bleed vertical 9:16 cinematic photorealistic image.
Reference image: recurring physician identity and visual style only, not exact composition.
Elderly Chinese physician, naturally wrinkled warm face, fine white beard, white hair in jade-pinned topknot,
a few fresh small herb sprigs beside temple, airy light tea-brown cross-collar robe, natural fabric grain.
Thriving woodland courtyard, soft diffuse natural light, blurred green leaves and circular bokeh,
shallow depth, fresh muted colors, subtle film halation, natural hands and realistic skin.
Actual shot: [具体景别、人物关系、动作节点、物件、空间、昼夜、光线、画面重点].
Keep critical face and object away from cropping edges; reserve lower-middle for subtitles added later.
No writing, subtitles, border, logo, watermark, medical guarantee or magical visual effects.
```

绘图工具实际接口由宿主发现。Codex有内置image_gen时按其工具规范逐资产调用；每个独立资产一个提示词，不用三张同一提示词变体冒充三个不同的内容镜头。风格参考在使用前先查看。

## 骨骼镜头模板

```text
ONE vertical 9:16 photorealistic close/detail image of a CLEAN IVORY FEMUR TEACHING MODEL,
recognizable rounded head, oblique neck, shaft, and a cutaway showing a compact outer cortex
and interconnected inner trabecular lattice; anatomically plausible physical educational prop.
On dark natural wood against soft deep-green woodland courtyard bokeh, diffuse natural light,
strong ivory-on-green silhouette, tactile realistic surface. [本镜头具体构图]
No actual remains, blood, flesh, marrow, skull, injury, shattered pieces, patient scan,
density measurements, before-after diagnosis, food entering bone or miraculous repair.
No text; the editor will add “骨骼示意”.
```

根据台词选股骨、腰椎或关节模型。模型参考的是可辨识外形和结构，不承诺像专业解剖图谱一样精确；明显畸形应重做。不要把“骨量流失”画成茶水倒上去当场腐蚀，也不要把“晒太阳”画成光线进入骨头马上变实。

原项目的骨形态方向查阅[NIAMS骨组织说明](https://www.niams.nih.gov/health-topics/what-bone)；未来涉及医学机制时另按当期可靠资料核查，不用该参考替整个健康榜单背书。

## 细节镜头要防角色参考污染

把完整人物参考附在每个物件特写上，模型可能自动加回人物、骨架或药案。项目曾把“手背见自然光”生成成“郎中拿骨模型”，修正方法是单独生成只含双手与前臂的图，明确无脸、无骨、无道具，并预留左右安全边距。

类似地，淡茶、食物、玻璃反射和骨小梁极近景可省略全身人物参考，只保留配色与环境描述。对只有双手的画面，别让白发、玉簪描述占据提示词主体。

## 生成后的目视检查

- 人物身份、衣料、色调、光线与系列是否统一；健康人物不应被画成夸张病容。
- 手指、握持、模型支架和桌面接触是否自然；不要仅靠提示词断言“五指正确”。
- 骨模型能否在手机缩略图中识别，避免海绵／珊瑚状不明物体。
- 玻璃是否真实可见，夜间手机是否无无关文字，食材和器型是否与台词对应。
- 实际输出的宽高比、源分辨率与裁切安全；标题区和字幕区会不会压住眼睛、骨头头部或手。

先总览再看关键大图。迭代只针对实际观察到的问题，保留版本和最终提示词。新增图后更新`asset-sources.json`及场景文件引用，重新渲染对应缓存，不能只换了草稿图片却把旧成片交付。
