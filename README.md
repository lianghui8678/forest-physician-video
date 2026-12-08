# forest-physician-video (v1.0.0)

**写实林间郎中竖屏视频工坊 Agent Skill**

把中文文案与指定原音制作成 15 分钟以内的写实林间郎中 `1080×1920` 竖屏视频，包含单行 ≤10 字短字幕、应景镜头与骨骼教学模型示意、剪映专业版可编辑草稿及 3 张 `1080×1440` 视频号封面。

## 核心特性

- **原音保留与纯旁白策略**：输入 AAC 原音直拷封包，默认不添加背景音乐与动作音效。
- **实测字幕与十字限制**：先通过本地 Faster-Whisper 实测词级时间戳再按自然语意拆行，所有字幕、章标题与骨骼示意标识均单行 ≤10 个可见字符。
- **骨骼主题与五景别分镜**：在骨骼/骨密度等口播词位自动规划并覆盖清晰可辨的象牙白教学骨模型画面，交替组合 `远/全/中/近/特` 五类景别与缓推/缓拉运镜。
- **可编辑剪映草稿**：保留每张图片原生缩放关键帧、叠化转场、短字幕、开源毛笔章标题与原 PCM 旁白，支持跨目录运行 `修复素材路径.py`。
- **三张独立视频号封面**：支持三款差异化构图与 `1080×1440` JPG/PNG + 预览 + ZIP 打包导出。

## 快速接入

### 方式一：直接 `git clone` 到工作区

```bash
git clone https://github.com/lianghui8678/forest-physician-video.git .agents/skills/forest-physician-video
```

### 方式二：下载 Release 安装包

在 GitHub Releases 下载 `forest-physician-video-v1.0.0-安装包.zip`（或 `.skill`），解压后运行：

```powershell
.\安装Skill.ps1 -ProjectRoot "D:\projects\my-video-workspace"
```

### 环境准备与验收

```powershell
python scripts/bootstrap.py --venv ".video-runtime"
python scripts/smoke_test.py --output "./runs/_smoke_test"
```

详细操作见 [SKILL.md](./SKILL.md) 与 [安装手册](./references/installation.md)。

## 许可与声明

本仓库包含开源字体 `MaShanZheng-Regular.ttf`（SIL OFL 1.1）与最小技术验收参考图，不含任何模型权重、个人录音、克隆音色档案或私有密钥。详见 [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)。
