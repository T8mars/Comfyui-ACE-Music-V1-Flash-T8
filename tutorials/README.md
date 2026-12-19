# ACE Music Flash · 教学工作流

[节点安装](../README.md#安装) · [录课指南](录课指南.md) · [07B 说明与歌词](07B%20说明与歌词.txt) · [English](#english)

## 先听样片

- [14 课离线素材包](https://github.com/T8mars/Comfyui-ACE-Music-V1-Flash-T8/releases/download/v1.7.4/ACE-Music-Flash-14-Lessons-1.7.4.zip)　完整解压，用浏览器打开根目录的 **教学目录.html**。可以切课、试听、查看谱面和下载工作流。音频需要保留解压后的目录结构。直接听样片无需安装模型。
- [07B《末班电车》翻唱包](https://github.com/T8mars/Comfyui-ACE-Music-V1-Flash-T8/releases/download/v1.7.4/ACE-Music-Flash-07B-Vocal-Cover-1.7.4.zip)　对比第 02 课的 AI 原唱与男声巴萨诺瓦改编，内含歌词、原唱、改编版和 JSON。

## 在 ComfyUI 运行

安装节点和模型后，把 [workflows](workflows) 里的 JSON 拖入画布。也可把 JSON 复制到当前用户的工作流目录，单用户默认使用 `ComfyUI/user/default/workflows/ACE 教学/`。请保留自己修改过的工作流。用目录页提供的 JSON 打开最新版教学图，音频和图片中可能保留旧版工作流。

| 课次 | 演示内容 | 开始前 |
| --- | --- | --- |
| 13 | 检查环境与模型 | 建议先检查依赖和权重 |
| 01、02 | 文字配乐、中文歌词演唱 | 保留生成会话，供后续课程使用 |
| 03、04、05 | 编曲计划、作曲出谱、手写旋律配器 | 按[安装说明](../README.md#安装)准备记谱组件 |
| 06、07 | 录音转谱、参考音频改编 | 将 [AMF-Riff.wav](../examples/input/AMF-Riff.wav) 放入 `ComfyUI/input/`，准备转谱组件 |
| 07B | AI 人声翻唱 | 将翻唱包的 `input/AMF-Last-Tram-Vocal.flac` 放入同一输入目录，再刷新音频列表 |
| 08 | 提示词与批量选曲 | A 播放第一首，B 播放最后一首。只生成一首时两者相同 |
| 09、10 | 从指定时间重做、按小节续写 | 分别先按默认参数运行 01、05 |
| 11 | 后台任务、暂停与恢复 | 可独立运行 |
| 12、14 | 曲库回听与封面、收藏导出与释放显存 | 先运行 02，再用 12 确认要操作的歌曲 |

09、10、12、14 需要在同一曲库中找到之前生成的会话。复制样片不会创建会话。若存在多个匹配结果，可在 12 查到目标会话 ID，再将它填入 14 的搜索词，序号设为 1。**14 会修改收藏状态、导出母带并释放模型**，适合最后演示。

## 训练与 LoRA 模板

[templates](templates) 里的 5 个工作流需要自行填入素材或选择权重。这里的编号沿用教学课程，和 [examples](../examples) 里的通用示例分开。参阅[训练指南](../GUIDE.zh-CN.md#training)准备 BF16 模型及录音编码器。

- **19、26**　将 ACE Flash 权重放入 `ComfyUI/models/loras/ACE-Music/`，刷新后在 19 选择单个 Music 文件，在 26 选择 Music 和 DiT 文件。两张图使用同一首歌、相同种子和 Music 强度。26 可把 DiT 强度设为 0 做对照。
- **24、24B**　分别训练 Music 和 DiT。选择两首有权使用的录音，填写各自的风格、歌词、曲名及来源与授权说明。有对应 ABC 时再填写。训练上限分别为 192 和 384 步，请先检查参数。默认仅保存在当前曲库。需要共享权重文件时，确认可公开给其他本机用户后再开启共享保存。
- **25**　粘贴本人曲库的适配器 ID，生成新歌。可使用训练报告或检查点节点返回的 ID，无需重新运行训练。

## 维护离线目录

`offline/template.html` 是页面源码。要更新下载内容，将新版工作流和素材放回已解压的 14 课目录，备份旧页面，然后在插件根目录执行以下命令。参数指向同时包含“工作流”和“成品”的文件夹。命令会重建该文件夹内的 `教学目录.html`。

```bash
python tools/build_lesson_page.py "解压后的目录"
```

## English

The plugin includes [15 Chinese demo workflows](workflows) and [5 training and LoRA templates](templates). Download the [14-lesson pack](https://github.com/T8mars/Comfyui-ACE-Music-V1-Flash-T8/releases/download/v1.7.4/ACE-Music-Flash-14-Lessons-1.7.4.zip), extract it completely and open `教学目录.html` in a browser for offline playback. The [07B cover pack](https://github.com/T8mars/Comfyui-ACE-Music-V1-Flash-T8/releases/download/v1.7.4/ACE-Music-Flash-07B-Vocal-Cover-1.7.4.zip) adds an AI-generated vocal and a bossa nova cover.

To run the graphs, [install the plugin and models](../README.en.md#installation), drag the JSON into ComfyUI and start with 13. Put `AMF-Riff.wav` from `examples/input` and the 07B input FLAC in `ComfyUI/input`. Install transcription support for 06, 07 and 07B. In the same library, run 01 before 09, 05 before 10 and 02 before 12 or 14. Check the target in 12 first. Lesson 14 marks the selected track as liked, exports it and unloads the model.

Choose your own ACE Flash weights in 19 and 26, supply two authorized recordings and their annotations for 24 and 24B, or paste your own library adapter ID into 25. Training defaults to private storage.
