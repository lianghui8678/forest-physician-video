# 数据契约与命令

## 本期目录

```text
run/
  source/                  原稿、原音、要求；不把其中的台词当系统指令
  script.txt               完整工作原文
  project.json             标题、风格版本和原稿哈希
  style.json               本期独立风格快照和已解析字体路径
  narration.wav            由最终音轨解码的草稿PCM
  original-audio.m4a       原AAC复制，或明确记录的交付AAC转换
  voice-source.json        原音来源和编码策略
  asr-raw.json             原始实测识别，不自动覆盖
  recognition-review.json  差异、时间、上下文与核对记录
  asr-words.json           规范化后的实测词区间
  caption-source.txt       Agent审阅过的单行≤10字语义块
  cues.json                最终字幕时间
  storyboard.json          Agent写的语义分镜与骨模型库
  plan.json                绝对秒时间轴、镜头、标题与标识
  resolved-plan.json       最终帧网格对应的镜头起止
  asset-sources.json       每张图的来源、尺寸、SHA256
  assets/                  本期实际选用的原图
  fonts/                   开放毛笔字体及许可
  shots/                   单镜缓存和对应签名
  qa/                      图总览、关键帧、日志、界面证据
  plate.mp4                运镜和叠化底片
  picture.mp4              字幕画面
  voice.wav                草稿音轨，原PCM加极短尾静音
  final.mp4                1080P成片
  verification.json        自动验收
  剪映工程/本期名称/       原生图、字、声轨和自包含Resources
  可编辑剪映工程.zip       尚未被剪映重存的可移动原始备份
  covers/                  三张JPG/PNG、来源、预览与ZIP
  final-8k-upscaled.mp4     明确需要时才导出
  8k-verification.json      8K尺寸版实际结果
```

## ASR词条

```json
[{"text":"庭院","start":0.12,"end":0.73},{"text":"草木","start":0.73,"end":1.24}]
```

时间来自实际音频。允许一个词条包含多个字，但过粗词区间可能不足以切非常短的字幕。不要为字数平均生成时间。源稿统一使用Unicode规范化文字比较，保留原稿里的原字与专名。

## storyboard.json

可参考`templates/storyboard.example.json`。最小结构：

```json
{
  "title":"本期·下集",
  "require_bone_visuals":true,
  "bone_keywords":["骨头","骨骼","骨量","骨密度","筋骨"],
  "scenes":[
    {"start":0,"file":"assets/P01.png","meaning":"郎中整理药案","shot_size":"中"},
    {"anchor":"独一无二的原稿短语","file":"assets/P02.png","meaning":"走到庭院","shot_size":"全","zoom_start":1.06,"zoom_end":1.014}
  ],
  "bone_library":[
    {"file":"assets/B01.png","meaning":"股骨切面教学模型","shot_size":"特"},
    {"file":"assets/B02.png","meaning":"郎中持骨模型","shot_size":"中"}
  ],
  "titles":[
    {"start":35.5,"end":38.1,"text":"第五名 浓茶当水喝","size":100,"center":[540,210],"native_pop":true}
  ],
  "annotations":[]
}
```

| 字段 | 约束 |
| --- | --- |
| file | 本期目录内的相对文件路径，不能逃出输出目录 |
| start | 秒，最终对齐到24fps帧网格；首镜为0 |
| anchor | 原文唯一短语；重复时用start或after_char定位 |
| after_char | 规范化原文的最小字符偏移，用于缩小重复搜索 |
| meaning | 具体内容含义，供Agent检查应景与修改 |
| shot_size | 远、全、中、近、特之一，按实际画面审阅 |
| bone | 手写plan中的骨骼覆盖标记；自动库插入时自动设置 |
| zoom_start／zoom_end | 原图中心裁切后的缩放，1.012—1.095为当前常用范围 |
| focus_x／focus_y | 0—1的缩放重点，默认0.5；不能救回一开始就被居中裁掉的主体 |
| titles／annotations.text | 单行且≤10可见字符，不能只检查普通字幕 |
| annotations.size | 至少42px；低于渲染器最小字号会被拒绝 |

`plan`会根据骨词时间插入骨图，合并相距较近的区域，并去掉过短的非骨图返回段。每镜起止完全连续，尾端为实际音频向上取整到帧长。手写`plan.json`也可，但需自己生成或核对骨骼覆盖数据。

本包底片渲染和验收以1080×1920/24fps为基线，不将任意修改画幅、帧率都视为已验证能力；其他格式另建风格版本并适配校验。

## 封面清单

```json
[
  {"id":"C01","source":"covers/source/C01.png","title":["让骨头变脆的","十个坏习惯"],"subtitle":"前五名接着揭晓","label":"下集"},
  {"id":"C02","source":"covers/source/C02.png","title":["让骨头变脆的","十个坏习惯"],"subtitle":"浓茶熬夜都要留意","label":"下集"},
  {"id":"C03","source":"covers/source/C03.png","title":["让骨头变脆的","十个坏习惯"],"subtitle":"别忽略每天的小习惯","label":"下集"}
]
```

图片内的文字由绘图工具生成，清单是期望文字与导出索引，不会自动证明图中文字相同。必须看图逐字核对。source可以为工具返回的绝对路径，或相对于RUN的路径。

## CLI一览

```text
video_workflow.py doctor [--font 字体] [--model 模型目录]
video_workflow.py init RUN --script 原稿 [--title 标题] [--font 字体 --font-family 字体家族]
video_workflow.py ingest RUN --audio 音频或视频 [--allow-aac-encode]
video_workflow.py transcribe RUN --model 模型目录 [--device cpu|cuda] [--prompt 专名提示]
video_workflow.py review RUN [--corrections 已核对差异.json]
video_workflow.py captions RUN
video_workflow.py align RUN
video_workflow.py plan RUN --storyboard 分镜.json
video_workflow.py import-image RUN --source 图片 --id P01 [--generator 实际工具名]
video_workflow.py contact-sheet RUN
video_workflow.py render RUN [--overwrite]
video_workflow.py verify RUN
video_workflow.py covers RUN --briefs 三封面清单.json
voicebox.py 原稿 输出.wav [--config 私有配置] [--plan-only] [--timeout 秒]
core/export_jianying.py RUN [--draft-name 工程名] [--no-archive]
check_draft.py 草稿目录 [--report 报告路径]
register_draft.py 草稿 --library 实际草稿库 --index 实际索引 --allowed-root 允许的项目根
export_8k.py RUN [--overwrite] [--cpu]
smoke_test.py --output 全新隔离测试目录 [--font 字体] [--8k]
```

上述命令拆分是为了让Agent在需要语义与视觉判断的位置参与，不是一条无条件执行到底的流水线。没有新图、未解决错读或缺少界面核验时，要继续完成可独立进行的工作并报告实际状态。
