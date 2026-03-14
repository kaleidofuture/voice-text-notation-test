"""
OpenAI TTS APIを使って各表記パターンの音声を一括生成するスクリプト。
要: OPENAI_API_KEY 環境変数
"""

import json
import os
from pathlib import Path

from openai import OpenAI

# 検証する音声モデル・声
MODELS = ["tts-1", "tts-1-hd"]
VOICES = ["alloy", "nova", "shimmer"]  # 日本語に比較的強い声を選択

OUTPUT_DIR = Path(__file__).parent.parent / "output" / "openai_tts"
TEST_CASES_PATH = Path(__file__).parent.parent / "test_texts" / "test_cases.json"


def generate_audio(client: OpenAI, text: str, model: str, voice: str, output_path: Path):
    """OpenAI TTSで音声を生成"""
    response = client.audio.speech.create(
        model=model,
        voice=voice,
        input=text,
        response_format="mp3",
    )
    response.stream_to_file(str(output_path))
    print(f"  ✓ {output_path.name}")


def main():
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("エラー: OPENAI_API_KEY 環境変数を設定してください")
        return

    client = OpenAI(api_key=api_key)

    with open(TEST_CASES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    for model in MODELS:
        for voice in VOICES:
            voice_dir = OUTPUT_DIR / f"{model}_{voice}"
            voice_dir.mkdir(parents=True, exist_ok=True)

            print(f"\n=== {model} / {voice} ===")

            for case in data["test_cases"]:
                case_id = case["id"]
                category = case["category"]
                print(f"\n  [{category}] ({case_id})")

                for variant_name, text in case["variants"].items():
                    filename = f"{case_id}__{variant_name}.mp3"
                    output_path = voice_dir / filename
                    generate_audio(client, text, model, voice, output_path)

    print("\n完了！output/openai_tts/ 以下に音声ファイルが生成されました。")


if __name__ == "__main__":
    main()
