# ACE Music V1 Flash for ComfyUI

[简体中文](README.md) · **English**　|　[Model weights](https://huggingface.co/t8star/ACE-Music-V1-Flash-Comfy) · [Workflows](examples) · [Detailed guide in Chinese](GUIDE.zh-CN.md)

Generate songs from prompts and lyrics, edit ABC scores, or rearrange a reference recording with [ACE Music](https://acemusic.ai) v1 Flash. The pack includes 21 native ComfyUI nodes and 17 example workflows for generation, preview, session recovery, retakes and export.

![Native ComfyUI vocal workflow](samples/ComfyUI.png)

[Piano trio · 6 s](samples/piano-trio.flac) · [Bossa nova cover · 8 s](samples/bossa-cover.flac) · [Streaming example · 65 s](samples/stream.mp3)

## Installation

1. Search for `ace-music-v1-flash-t8` in ComfyUI Manager and check that the publisher is `t8star`. For a manual installation, run this command inside `ComfyUI/custom_nodes`.

```bash
git clone https://github.com/T8mars/Comfyui-ACE-Music-V1-Flash-T8.git ace-music-v1-flash-t8
```

2. Open the node directory and use **ComfyUI's own Python**. Run the first command for manual installation and the second only if you need the weights. Existing models can go under `ComfyUI/models/ace_music_v1_flash/`. Alternatively, set `AMF_MODELS` to the directory containing `config.json`, `dit/`, `decoder/` and the language model.

```bash
python -m pip install -r requirements.txt
python setup.py --download --precision bf16 --verify
```

3. Restart ComfyUI. Run [11 Diagnostics](examples/11-diagnostics.json) and check `installed`, `model.ready` and `in_process`. Open [01 Quick start](examples/01-quick-start.json) and enter a style and lyrics. Leave lyrics blank for instrumental music.

### In-process generation and memory management

Select **`comfy`** in Load models or open [12 Low memory](examples/12-staged-low-memory.json). Generation uses ComfyUI's process, PyTorch and model manager. The node follows the host's dynamic VRAM setting and falls back to the standard ModelPatcher on older builds. After loading, check `model_management` in Diagnostics for the actual device and `dynamic` flag.

- `auto` prefers a compatible host. Transformers must support Qwen3.5. The node leaves Torch, CUDA, NumPy and Transformers versions unchanged. Existing isolated installations remain available for incompatible hosts. Music generation stays in the host when you select `comfy`.
- [BF16, INT8 and INT4 checkpoints](https://huggingface.co/t8star/ACE-Music-V1-Flash-Comfy) work in process. Quantized LM projections stay packed. Compatible PyTorch builds use packed kernels with BF16 activations. Other devices use bounded tiles. Check `model_management.lm_compute` and `packed_kernels` after loading.
- **Optional transcription** uses the host CPU. With a compatible torchaudio installed, run `python -m pip install mir_eval pretty_midi mido` and `python setup.py --transcription-host` in ComfyUI's Python. Set `AMF_SHEETSAGE2` to reuse the directory containing both model folders. Set `AMF_TRANSCRIPTION=host` to require in-process transcription. Existing isolated installations remain available in auto mode.

## Workflows

| Task | Examples |
| --- | --- |
| Vocals and batches | [17 Chinese vocals](examples/17-chinese-vocal.json) · [06 Batch generation](examples/06-batch-chinese.json) |
| Score editing and playback | [04 Edit ABC](examples/04-edit-abc.json) · [15 Preview a score](examples/15-sheet-and-audio.json) |
| Rearrange a recording | [05 Transcribe and cover](examples/05-transcribe-cover.json) requires the optional transcription components |
| Continue an existing song | [07 Resume](examples/07-resume.json) · [08 Retake by time or bar](examples/08-retake.json) · [14 Wait and export](examples/14-wait-and-export.json) |

[API workflows](examples/api) · [Validation notes](VALIDATION.md) · [Report an issue](https://github.com/T8mars/Comfyui-ACE-Music-V1-Flash-T8/issues)

## License

The node code uses [Apache-2.0](LICENSE). The weights are subject to the [ACE Music v1 Flash Community License](licenses/ACE-Music-Community.txt). Optional transcription models use CC BY-NC 4.0. See [NOTICE](NOTICE) for attribution.

## T8star

[Bilibili](https://space.bilibili.com/385085361) · [YouTube](https://www.youtube.com/@T8star-Aix/) · [Hugging Face](https://huggingface.co/t8star) · [Free gallery](https://www.openzhenzhen.com) · [ComfyUI bundle](https://pan.quark.cn/s/264edb7e36bd) · [Online AI apps](https://www.runninghub.ai/zh-cn/user-center/1907375370302308353/userPost?inviteCode=rh-v1121) · [API signup](https://api.seedance.nz/sign-up?aff=5f4w)

The online apps and API links include referral parameters. Neither service is required for local use.
