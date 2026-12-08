# 随包资源与第三方依赖说明

- `assets/fonts/MaShanZheng-Regular.ttf`：Copyright 2018 The Ma Shan Zheng Project Authors；按SIL Open Font License 1.1分发，完整许可在同目录`OFL.txt`。未修改字体。
- `assets/reference`：本系列由Codex内置图像工具生成的AI角色、骨骼教学模型及封面示例，按用户要求随工作流程一起分享作风格参考。它们不是患者照片、文物图谱或真实医生背书。
- `scripts/core/pipeline.py`、导出脚本及其封装：由本项目已经验证的本地制作代码整理，移除旧项目路径和默认配乐，并附可复现验证。未把第三方库源码或软件二进制复制进包。
- Pillow、numpy、pyJianYingDraft、Faster Whisper、CTranslate2、huggingface-hub：使用者按需要通过各自发行渠道安装，遵循相应项目许可；包内requirements不等于附带其二进制。
- FFmpeg、剪映、Voicebox、Python解释器与Whisper权重均不随包提供；它们的软件、模型、配音和素材许可由使用者依据实际来源核对。
- 微软雅黑属于系统字体，本包只在Windows使用已安装字体，不转发其文件。非Windows环境使用自行安装且获许可的中文字体，并记录实际家族与路径。

未附带任何用户原始录音、克隆音色档案、真实profile_id、账号令牌、Cookie或个人界面截图。分享Skill不等于授权发布用户视频、传播他人的声音或访问其账号。
