from __future__ import annotations

import argparse
from pathlib import Path

import sentencepiece as spm

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_MODEL_PATH = BASE_DIR / "gemini_style.model"
DEFAULT_TEXT = "LLMs aren’t magic—they’re statistics at scale."


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Encode text using a trained tokenizer.")
	parser.add_argument(
		"--model",
		type=Path,
		default=DEFAULT_MODEL_PATH,
		help="Path to the SentencePiece .model file.",
	)
	parser.add_argument(
		"--text",
		type=str,
		default=DEFAULT_TEXT,
		help="Input text to tokenize.",
	)
	return parser.parse_args()


def encode_text(model_path: Path, text: str) -> None:
	processor = spm.SentencePieceProcessor()
	processor.Load(str(model_path))

	tokens = processor.encode(text, out_type=str)
	ids = processor.encode(text, out_type=int)

	print("Tokens:", tokens)
	print("Token IDs:", ids)
	print("Token Count:", len(tokens))


def main() -> None:
	args = parse_args()
	encode_text(model_path=args.model, text=args.text)


if __name__ == "__main__":
	main()
    