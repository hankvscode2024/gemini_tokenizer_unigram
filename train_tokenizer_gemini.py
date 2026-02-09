from __future__ import annotations

import argparse
from pathlib import Path

import sentencepiece as spm

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CORPUS_PATH = BASE_DIR / "corpus.txt"
DEFAULT_MODEL_PREFIX = BASE_DIR / "gemini_style"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Train a SentencePiece tokenizer in a Gemini-style configuration."
    )
    parser.add_argument(
        "--corpus",
        type=Path,
        default=DEFAULT_CORPUS_PATH,
        help="Path to training corpus text file.",
    )
    parser.add_argument(
        "--model-prefix",
        type=Path,
        default=DEFAULT_MODEL_PREFIX,
        help="Output model prefix (creates .model and .vocab).",
    )
    parser.add_argument(
        "--vocab-size",
        type=int,
        default=80,
        help="Vocabulary size for the tokenizer.",
    )
    parser.add_argument(
        "--model-type",
        type=str,
        default="unigram",
        choices={"unigram", "bpe", "word", "char"},
        help="SentencePiece model type.",
    )
    parser.add_argument(
        "--character-coverage",
        type=float,
        default=0.9995,
        help="Character coverage for SentencePiece training.",
    )
    return parser.parse_args()


def train_tokenizer(
    corpus_path: Path,
    model_prefix: Path,
    vocab_size: int,
    model_type: str,
    character_coverage: float,
) -> None:
    spm.SentencePieceTrainer.Train(
        input=str(corpus_path),
        model_prefix=str(model_prefix),
        vocab_size=vocab_size,
        model_type=model_type,
        character_coverage=character_coverage,
        pad_id=0,
        unk_id=1,
        bos_id=2,
        eos_id=3,
    )


def main() -> None:
    args = parse_args()
    train_tokenizer(
        corpus_path=args.corpus,
        model_prefix=args.model_prefix,
        vocab_size=args.vocab_size,
        model_type=args.model_type,
        character_coverage=args.character_coverage,
    )


if __name__ == "__main__":
    main()
