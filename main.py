#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import argparse

# Fix Windows UTF-8 output
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

MODEL_REPO = "pnnbao-ump/VieNeu-TTS-v3-Turbo"

# Try to import vieneu (VieNeu-TTS)
try:
    from vieneu import Vieneu
    VIENEU_AVAILABLE = True
except ImportError:
    VIENEU_AVAILABLE = False
    print("⚠️  VieNeu-TTS chưa được cài. Chạy: pip install vieneu")


def create_tts():
    """Initialize VieNeu-TTS v3 Turbo from HuggingFace."""
    return Vieneu(mode="v3turbo", backbone_repo=MODEL_REPO)


def parse_voice_label(label):
    """Parse SDK label like 'Nữ · Bắc · Phong cách tự nhiên'."""
    parts = [p.strip() for p in label.split("—")[-1].split("·")]
    gender = parts[0] if parts else "—"
    style = parts[-1] if len(parts) > 1 else "—"
    return gender, style


def get_available_voices(tts=None):
    """Return list of (voice_id, gender, style, full_label)."""
    if tts is None:
        tts = create_tts()
    voices = []
    for label, voice_id in tts.list_preset_voices():
        gender, style = parse_voice_label(label)
        voices.append((voice_id, gender, style, label))
    return voices


def get_default_voice(tts=None):
    """Return SDK default voice id."""
    if tts is None:
        tts = create_tts()
    voices = get_available_voices(tts)
    return voices[0][0] if voices else None


def resolve_voice(voice_name, tts=None):
    """Validate voice name; return None to use SDK default."""
    if not voice_name:
        return None

    if tts is None:
        tts = create_tts()

    available = {voice_id for voice_id, _, _, _ in get_available_voices(tts)}
    if voice_name not in available:
        names = ", ".join(sorted(available))
        raise ValueError(f"Giọng '{voice_name}' không tồn tại. Các giọng có sẵn: {names}")

    return voice_name


def synthesize_vieneu(text, output_file, language, voice=None):
    """
    Generate speech using VieNeu-TTS v3 Turbo.

    Args:
        text (str): Text to synthesize
        output_file (str): Output MP3/WAV file path
        language (str): '1' for Vietnamese, '2' for English
        voice (str): Built-in voice name (optional)

    Returns:
        bool: Success status
    """
    if not VIENEU_AVAILABLE:
        print("❌ VieNeu-TTS không khả dụng")
        return False

    try:
        print(f"🔄 Đang tải VieNeu-TTS v3 Turbo ({MODEL_REPO})...")
        tts = create_tts()
        voice = resolve_voice(voice, tts)

        style = "tu_nhien"
        if language == '2':
            print("🌐 Ngôn ngữ: English")
        else:
            print("🌐 Ngôn ngữ: Tiếng Việt")

        if voice:
            for voice_id, gender, voice_style, _ in get_available_voices(tts):
                if voice_id == voice:
                    print(f"🎙️  Giọng: {voice} ({gender} · {voice_style})")
                    break
            else:
                print(f"🎙️  Giọng: {voice}")
        else:
            print("🎙️  Giọng: mặc định của model")

        print(f"📖 Phong cách: {style}")
        print(f"✍️  Độ dài văn bản: {len(text)} ký tự")
        print()

        print("🔊 Đang tạo giọng nói...")
        infer_kwargs = {"text": text, "style": style}
        if voice:
            infer_kwargs["voice"] = voice
        audio = tts.infer(**infer_kwargs)

        output_wav = output_file.replace('.mp3', '.wav')
        print(f"💾 Đang lưu {output_wav}...")
        tts.save(audio, output_wav)

        if output_file.endswith('.mp3'):
            try:
                import subprocess
                print("🎵 Đang chuyển sang MP3...")
                subprocess.run([
                    'ffmpeg', '-i', output_wav, '-q:a', '9',
                    output_file, '-y', '-loglevel', 'quiet'
                ], check=True)
                os.remove(output_wav)
                print(f"✅ Hoàn tất! Đã lưu: {output_file}")
            except Exception:
                print("⚠️  Bỏ qua chuyển MP3 (không tìm thấy ffmpeg)")
                print(f"✅ Đã lưu WAV: {output_wav}")
                return True
        else:
            print(f"✅ Hoàn tất! Đã lưu: {output_wav}")

        return True

    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False


def list_voices():
    """List available VieNeu built-in voices."""
    if not VIENEU_AVAILABLE:
        return

    try:
        tts = create_tts()
        voices = get_available_voices(tts)
        print(f"\n🎙️  Giọng có sẵn — VieNeu-TTS v3 Turbo ({len(voices)} giọng):\n")
        print(f"{'Giọng':<14} {'Giới tính':<8} {'Phong cách':<28} {'Mô tả'}")
        print("-" * 72)

        default_voice = getattr(tts, "_default_voice", None)
        for voice_id, gender, style, label in voices:
            note = "mặc định" if voice_id == default_voice else ""
            print(f"{voice_id:<14} {gender:<8} {style:<28} {note}")

        print(f"\nModel: {MODEL_REPO}")
        print('Dùng: python main.py script.txt -v "Xuân Vĩnh"')
    except Exception as e:
        print(f"Lỗi khi liệt kê giọng: {e}")


def prompt_voice_selection(tts):
    """Interactive voice picker."""
    voices = get_available_voices(tts)
    if not voices:
        return None

    print("\n🎙️  Chọn giọng nói:")
    default_voice = getattr(tts, "_default_voice", None) or voices[0][0]
    for i, (voice_id, gender, style, _) in enumerate(voices, 1):
        default = " (mặc định)" if voice_id == default_voice else ""
        print(f"  {i:>2}. {voice_id} — {gender}, {style}{default}")

    try:
        choice = input(f"\nChọn số hoặc tên giọng [{default_voice}]: ").strip()
    except EOFError:
        return default_voice

    if not choice:
        return default_voice

    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(voices):
            return voices[idx][0]
        print("⚠️  Số không hợp lệ, dùng giọng mặc định.")
        return default_voice

    for voice_id, _, _, _ in voices:
        if choice.lower() == voice_id.lower():
            return voice_id

    print(f"⚠️  Không tìm thấy giọng '{choice}', dùng giọng mặc định.")
    return default_voice


def get_user_input():
    """Get input file, language, voice, and output from user (interactive mode)."""
    print("\n" + "=" * 50)
    print("🎤 Vietnamese TTS — VieNeu-TTS v3 Turbo")
    print("=" * 50 + "\n")

    input_file = None
    if os.path.exists("script.txt"):
        try:
            response = input("Dùng 'script.txt'? (Y/n): ").strip().lower()
            if response in ['', 'y', 'yes']:
                input_file = "script.txt"
        except EOFError:
            input_file = "script.txt"

    if not input_file:
        try:
            input_file = input("Nhập đường dẫn file văn bản: ").strip()
        except EOFError:
            input_file = "script.txt"

    if not os.path.exists(input_file):
        print(f"❌ Không tìm thấy file: {input_file}")
        return None, None, None, None

    print("\n📖 Chọn ngôn ngữ:")
    print("  1. Tiếng Việt (mặc định)")
    print("  2. English")
    try:
        lang = input("Chọn (1/2): ").strip() or '1'
    except EOFError:
        lang = '1'

    if lang not in ['1', '2']:
        lang = '1'

    voice = None
    if VIENEU_AVAILABLE:
        try:
            tts = create_tts()
            voice = prompt_voice_selection(tts)
        except Exception as e:
            print(f"⚠️  Không thể tải danh sách giọng: {e}")

    default_output = input_file.replace('.txt', '_speech.mp3')
    try:
        output_file = input(f"File đầu ra [{default_output}]: ").strip() or default_output
    except EOFError:
        output_file = default_output

    return input_file, lang, output_file, voice


def main():
    parser = argparse.ArgumentParser(
        description='Chuyển văn bản thành giọng nói tiếng Việt (VieNeu-TTS v3 Turbo)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f'''
Ví dụ:
  python main.py script.txt
  python main.py script.txt -v "Phạm Tuyên"
  python main.py story.txt -v "Xuân Vĩnh" -o output.mp3
  python main.py --list-voices

Model: {MODEL_REPO}
        '''
    )

    parser.add_argument('input', nargs='?', help='File văn bản đầu vào')
    parser.add_argument('-l', '--lang', choices=['1', '2'], default='1',
                        help='Ngôn ngữ: 1=Tiếng Việt (mặc định), 2=English')
    parser.add_argument('-o', '--output', help='File MP3/WAV đầu ra')
    parser.add_argument('-v', '--voice', help='Tên giọng built-in (vd: "Phạm Tuyên", "Xuân Vĩnh")')
    parser.add_argument('--list-voices', action='store_true', help='Liệt kê các giọng có sẵn')

    args = parser.parse_args()

    if args.list_voices:
        list_voices()
        return

    if not args.input:
        input_file, language, output_file, voice = get_user_input()
    else:
        input_file = args.input
        language = args.lang
        output_file = args.output or input_file.replace('.txt', '_speech.mp3')
        voice = args.voice

    if not input_file:
        return

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read().strip()
    except Exception as e:
        print(f"❌ Lỗi đọc file: {e}")
        return

    if not text:
        print("❌ File trống")
        return

    success = synthesize_vieneu(text, output_file, language, voice=voice)

    if success:
        print("\n✨ Chuyển đổi hoàn tất!")
    else:
        print("\n❌ Chuyển đổi thất bại")


if __name__ == '__main__':
    main()
