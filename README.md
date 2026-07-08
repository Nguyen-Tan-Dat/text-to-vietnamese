# Vietnamese Text-to-Speech App 🎤

Convert Vietnamese text files to **professional-quality MP3 audio** using **[VieNeu-TTS v3 Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)**.

✅ **Natural voice. 48 kHz HD quality. No token needed.**

## Features

- ✅ Ultra-natural Vietnamese speech (VieNeu-TTS by pnnbao)
- ✅ 48 kHz high-fidelity audio quality
- ✅ **10 built-in Vietnamese voices** — chọn giọng bằng `-v "Tên giọng"`
- ✅ MP3/WAV output format
- ✅ Both Vietnamese & English support
- ✅ No API key required

## Installation

```bash
pip install -r requirements.txt
```

**First run downloads the VieNeu-TTS model (~1GB) from Hugging Face. This happens automatically.**

## Usage

### Quick Start

```bash
python main.py script.txt -l 1
```

This will:
1. Read `script.txt`
2. Generate `script_speech.mp3` in Vietnamese

### Command Line

```bash
# Tiếng Việt (giọng mặc định)
python main.py input.txt -l 1

# Chọn giọng cụ thể
python main.py input.txt -v "Phạm Tuyên"
python main.py input.txt -v "Xuân Vĩnh" -o giong_nam.mp3
python main.py input.txt -v "Ngọc Linh" -o giong_nu.mp3

# English
python main.py input.txt -l 2

# Custom output
python main.py input.txt -l 1 -o my_audio.mp3

# Liệt kê tất cả giọng có sẵn
python main.py --list-voices
```

### Examples

**Create text file:**
```bash
echo "Xin chào. Đây là bài kiểm tra cho ứng dụng chuyển văn bản thành tiếng nói." > script.txt
```

**Convert to speech:**
```bash
python main.py script.txt -l 1 -o output.mp3
```

**Output:** `output.mp3` ✅ (48 kHz HD quality)

## Advantages

- **Ultra-natural voice** - VieNeu-TTS trained on 10,000+ hours of bilingual data
- **HD audio** - 48 kHz quality for professional listening
- **Multiple voices** — 10 giọng built-in, gọi bằng tên qua `-v "Tên giọng"`
- **Instant generation** - Synthesis is fast once model loads
- **No setup** - Works offline once model is downloaded
- **Free** - Completely open-source, no costs

## How It Works

1. Reads your Vietnamese text file
2. Downloads VieNeu-TTS model (first run only, ~1GB)
3. Generates 48 kHz audio using neural networks
4. Converts to MP3 format (if ffmpeg available)
5. Saves as `filename_speech.mp3`

**First run:** 3-5 minutes (downloading model + generation)  
**Subsequent runs:** 10-30 seconds per text

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "vieneu not installed" | Run `pip install vieneu` |
| Model download slow | First run downloads ~1GB. Be patient! (Can take 5-10 min) |
| GPU not detected | Install CUDA 12.8+ for faster inference on NVIDIA GPUs |
| MP3 conversion fails | Install ffmpeg on your system (or keep .wav output) |
| "nv_one_logger" error | Update vieneu: `pip install --upgrade vieneu` |

## Tips

- **Best quality:** Use Vietnamese language setting (`-l 1`)
- **First run:** Model is cached after download, subsequent runs are fast
- **Long texts:** VieNeu handles any length without chunking
- **Custom voices:** `python main.py --list-voices` để xem danh sách giọng

## Supported Voices

10 giọng built-in — gọi bằng tên qua `-v`, không cần audio mẫu. Chạy `python main.py --list-voices` để xem danh sách đầy đủ từ SDK.

| Giọng | Giới tính | Phong cách |
|-------|-----------|------------|
| **Phạm Tuyên** *(mặc định)* | Nam | Tự nhiên |
| Trúc Ly | Nữ | Tự nhiên |
| Ngọc Linh | Nữ | Kể chuyện |
| Xuân Vĩnh | Nam | Tự nhiên |
| Thái Sơn | Nam | Kể chuyện |
| Thanh Bình | Nam | Kể chuyện |
| Minh Đức | Nam | Tin tức |
| Đoan Trang | Nữ | Tự nhiên |
| Mai Anh | Nữ | Tin tức |
| Thục Đoan | Nữ | Kể chuyện |

```bash
python main.py script.txt -v "Phạm Tuyên"
python main.py script.txt -v "Xuân Vĩnh"
```

> **Lưu ý:** [Trang HuggingFace](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo) có thể liệt kê tên giọng mới hơn (vd: Ngọc Lan, Mỹ Duyên). Tên giọng thực tế phụ thuộc phiên bản `vieneu` đã cài — dùng `--list-voices` để xem giọng khả dụng.

## Model Details

- **Model:** [pnnbao-ump/VieNeu-TTS-v3-Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- **Architecture:** VieNeu-TTS v3 Turbo
- **Sample rate:** 48 kHz (HD quality)
- **Training data:** 10,000+ hours of bilingual audio
- **Languages:** Vietnamese + English
- **Size:** ~1GB (downloaded on first run)
