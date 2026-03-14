"""
edge-tts を使って各表記パターンの音声を一括生成するスクリプト。
生成された音声を聴き比べて精度を評価する。
"""

import asyncio
import json
from pathlib import Path

import edge_tts

# 検証する音声モデル
VOICES = [
    "ja-JP-NanamiNeural",          # 日本語女性（標準）
    "ja-JP-KeitaNeural",           # 日本語男性（標準）
    "de-DE-FlorianMultilingualNeural",  # 多言語男性（ジャーナルで使用中）
]

RATE = "-5%"  # ジャーナルと同じ速度設定
OUTPUT_DIR = Path(__file__).parent.parent / "output" / "edge_tts"
TEST_CASES_PATH = Path(__file__).parent.parent / "test_texts" / "test_cases.json"


async def generate_audio(text: str, voice: str, output_path: Path):
    """edge-ttsで音声を生成"""
    for attempt in range(3):
        try:
            communicate = edge_tts.Communicate(text, voice, rate=RATE)
            await communicate.save(str(output_path))
            print(f"  OK: {output_path.name}")
            break
        except Exception as e:
            if attempt < 2:
                print(f"  RETRY ({attempt+1}): {output_path.name} - {e}")
                await asyncio.sleep(5)
            else:
                print(f"  FAIL: {output_path.name} - {e}")


async def main():
    with open(TEST_CASES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    for voice in VOICES:
        voice_dir_name = voice.replace("Neural", "").replace("-", "_")
        voice_dir = OUTPUT_DIR / voice_dir_name
        voice_dir.mkdir(parents=True, exist_ok=True)

        print(f"\n=== {voice} ===")

        for case in data["test_cases"]:
            case_id = case["id"]
            category = case["category"]
            print(f"\n  [{category}] ({case_id})")

            for variant_name, text in case["variants"].items():
                filename = f"{case_id}__{variant_name}.mp3"
                output_path = voice_dir / filename
                if not output_path.exists():
                    await generate_audio(text, voice, output_path)
                    await asyncio.sleep(1)
                else:
                    print(f"  SKIP: {output_path.name}")


if __name__ == "__main__":
    asyncio.run(main())
