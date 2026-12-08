# 环境、软件、工具与接口

## 必需项

| 能力 | 用途 | 安装包情况 | 核查方法 |
| --- | --- | --- | --- |
| Python 3.12 | 本机脚本与剪映草稿 | 附源码，不附解释器 | `python --version`；本机基线3.12.10 |
| FFmpeg + ffprobe | 音轨提取、运镜、叠化、字幕、编码解码 | 不附二进制 | `doctor`，并实际编码一小段 |
| Pillow + numpy | 文字宽度、预览、图像导出 | requirements列依赖 | `bootstrap.py`或现有环境 |
| 中文正文真字体 | 中文字幕 | 微软雅黑不随包分发 | `init --font ... --font-family ...` |
| Ma Shan Zheng | 毛笔标题 | 已附TTF和完整OFL | 源字体与导出日志 |
| 宿主图片生成能力 | 每期应景新图与封面 | 由宿主Agent提供 | 发现内置image_gen或已授权绘图服务 |
| pyJianYingDraft 0.3.1 | 可编辑剪映格式 | 通过requirements安装 | 实际生成并验证测试草稿 |

FFmpeg下载用[官方入口](https://ffmpeg.org/download.html)选择操作系统对应的构建来源。需要包含`ass`、`zoompan`、`xfade`、H264编码功能；仅仅找到文件名不等于功能可用。将其bin目录加入本次进程PATH即可，不必改系统全局设置。

[pyJianYingDraft官方项目](https://github.com/GuanYixuan/pyJianYingDraft)的版本和应用兼容性会变化。本包验证基线是0.3.1；实际剪映界面打开结果要单独核查，不能把结构正确当成跨版本完全兼容。CapCut和剪映不是同一种导出目标，不能把JSON直接改名就声称兼容。

## 可选本地转录

用[Faster Whisper官方实现](https://github.com/SYSTRAN/faster-whisper)。`requirements-asr.txt`安装运行库，模型权重需另行放在用户工作盘。`transcribe --model`只读本地模型，不会在渲染时悄悄下载。

CPU可先用`--device cpu`，CUDA用`--device cuda`及与CTranslate2版本匹配的GPU运行库。这里不强制某个CUDA大版本；先按实际库说明核查，再用本期短音频转录。Windows本机已有独立ASR运行目录时可设置本次进程变量`FOREST_ASR_SITE`、`FOREST_ASR_DLL_DIRS`指向使用者自己的site目录和DLL目录，分隔符由操作系统决定，不要复制别人电脑的绝对路径。

模型选择以可用硬件、中文识别及时间戳质量为准。项目实测曾使用large-v3-turbo本机模型，但模型没有打包。模型下载是单独显式操作：

```text
bootstrap.py --venv <环境目录> --with-asr --model-repo <确认过来源的仓库ID> --model-dir <工作盘模型目录>
```

模型体积可能很大，先使用已有模型。ASR服务返回粗粒度文本时不能据此伪造词时间；应换成支持词时间的引擎或强制对齐工具。

## 可选Voicebox

项目历史本机端口为`http://127.0.0.1:17493`，MCP入口为`/mcp`，客户端头示例`X-Voicebox-Client-Id: codex`。这是历史应用暴露的接口形态，使用另一台电脑时应检查该应用当前设置与工具清单。

配套CLI沿用已验证的本地HTTP路由：`GET /health`、`POST /generate`、`GET /history/{id}`、`GET /audio/{id}`。如果应用变更路由，适配后小段验证，不要把重试当作一定会成功；提交结果不明时保存任务状态并查历史，避免重复生成。完整细节见[旁白和字幕](audio-captions.md)。

提供者自己的配置示例位于`scripts/core/voicebox.example.json`，profile_id为空。配音脚本要求显式传入自己的配置，不读取安装包内的个人档案。仅有文案时，Agent可用已有授权；需要新建克隆时，依据实际声音权利和用户授权办理，不替另一台机器自动创建或传播克隆。

## 可选8K

1080P默认自动探测H264 NVENC，可用时加速，不可用时用libx264。8K脚本默认要求可用的CUDA缩放、HEVC NVENC和解码，先实际试两帧。只看到`hevc_nvenc`字符串不能证明硬件支持4320×7680。

默认8K失败不触发数小时CPU任务。使用者明确选择`--cpu`时可用libx265，需记录耗时和真实分辨率。两种方式都是尺寸放大，不增加原图本不存在的细节。

## 费用、账号和配额

FFmpeg/Python本地运行不消耗绘图或配音云服务配额，但使用电脑资源。宿主绘图工具、本地配音应用、可选云接口的账号、授权、价格、配额各自核对；不能沿用历史“每天几次”作为当前结论。没有提供任何账号令牌或收费API Key时，不要擅自改用新付费服务。

本技能不要求HeyGen、VoiceMagic或Fal账号，用户已经有原音时无需配音接口。若用户指定这些服务，再按实际连接能力和授权处理，原音要求仍优先。
