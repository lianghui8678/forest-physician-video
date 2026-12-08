# 安装、转发与调用

## 安装包里有什么

`forest-physician-video-v1.0.0-安装包.zip`包含标准技能目录、Windows安装入口、跨平台安装入口及本说明。`.skill`是仅含标准技能目录的ZIP格式副本；宿主有兼容导入器时可按其导入流程使用，没有导入器就解压普通ZIP。它不是为每一种Agent自动配置账号的EXE安装程序。

技能内有详细手册、可执行Python工具、风格快照、图片提示词模板、角色／骨模型／封面三类AI参考资产和Ma Shan Zheng开放字体及OFL许可。**不含用户原音、Voicebox克隆档案、个人profile_id、账号Cookie、令牌、FFmpeg二进制、剪映软件或Whisper模型权重。**

## Windows项目级安装

1. 将ZIP解压到你选择的工作盘。对本知识库用户，解压、环境、测试、输出均放D盘，不用C盘桌面或临时目录作交付位置。
2. 从解压目录运行，替换成自己的项目根目录：

```powershell
python .\forest-physician-video\scripts\install_skill.py --project-root 'D:\我的项目'
```

也可使用包装入口：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\安装Skill.ps1' -ProjectRoot 'D:\我的项目' -Python 'python'
```

`Bypass`只作用于该次进程，不修改全局执行策略；组织策略不允许时使用上面的Python命令或手工复制。

3. 安装器验证`SHA256SUMS.json`，将技能放入`D:\我的项目\.agents\skills\forest-physician-video`。已有相同版本返回已安装；存在其他版本时保留它并报错，不自动删目录或覆盖用户修改。
4. 重新打开或刷新宿主Agent的技能发现。当前会话的技能列表可能缓存，不保证写完目录即在当前下拉菜单出现。

## Linux／macOS或其他Agent

```bash
sh install.sh /your/project
# 或
python3 forest-physician-video/scripts/install_skill.py --project-root /your/project
```

Codex项目目录为`.agents/skills/forest-physician-video`。若宿主使用其他技能目录，如Claude Code的项目`.claude/skills`，显式指定最终技能目录：

```bash
python3 forest-physician-video/scripts/install_skill.py --target /your/project/.claude/skills/forest-physician-video
```

没有自动技能发现机制的Agent，直接让它读取`forest-physician-video/SKILL.md`，并允许它读取相邻references、scripts、assets目录。宿主调用语法可能不同，`$forest-physician-video`是本技能的Codex调用示例，不应假设所有Agent采用相同的触发符号。

## 初始化Python运行环境

技能安装只安装文件，不自动联网安装依赖，不修改MCP全局配置，也不自动启动配音或图片生成。

```powershell
$Skill = 'D:\我的项目\.agents\skills\forest-physician-video'
python "$Skill\scripts\bootstrap.py" --venv 'D:\我的项目\.video-runtime\.venv'
$Py = 'D:\我的项目\.video-runtime\.venv\Scripts\python.exe'
& $Py "$Skill\scripts\video_workflow.py" doctor
```

要在本机转录语音，再安装可选依赖：

```powershell
python "$Skill\scripts\bootstrap.py" --venv 'D:\我的项目\.video-runtime\.venv' --with-asr
```

已有可用的Python环境可直接运行，无需重复下载。FFmpeg、系统中文字体、Whisper模型和剪映应用另行检查，详见[环境和接口](environment.md)。本包以Python3.12／Windows为实测基线；其他系统的目录安装器可用，核心媒体处理取决于FFmpeg与字体，剪映库自动注册只实现Windows。

## 本知识库上的调用

本机技能源文件位于知识库`.agents/skills/forest-physician-video/SKILL.md`，后续可以说：

```text
用“写实林间郎中视频工坊”做下面这篇文案。
音频用我提供的文件，不要配乐音效，每行字幕最多10字。
全套交付：1080P视频、剪映草稿、三张封面。
```

如果只发文案，Agent应先读取本机配音配置，使用已授权的「百家男孩」档案；分享安装包不会把这个档案复制到其他人的电脑。另一台电脑需使用其本人已有且获授权的音色或提供成品录音。

## 分享给另一位Agent的交接话术

```text
请安装并读取随包的 forest-physician-video/SKILL.md。
先用 doctor 核对Python、FFmpeg、中文字体；仅安装本次需要的组件。
这是图片加运镜、实测字幕对齐和原音封装的工作流，图片需要你的原生绘图工具。
请输出到我指定的目录，保留原稿与原音，给真实的视频和剪映草稿。
你没有完成的接口、试听或剪映界面检查，请据实标注。
```

## 升级和重新打包

保留旧版本与修改记录，新版本用新目录验证后再切换。安装器不会自动替你删旧技能。维护者改好文档或脚本后执行：

```powershell
& $Py "$Skill\scripts\build_package.py" --output 'D:\我的项目\skill-release'
& $Py "$Skill\scripts\install_skill.py" --verify-only
```

打包会更新清单，排除缓存、`.venv`和`.local.json`。不要把其他名字的真实配置、用户录音或令牌放进技能目录；发布前检查文件清单。大模型权重、完整影片和环境不属于技能安装包。
