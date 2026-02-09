# Gemini-Style Tokenizer (SentencePiece)

This folder contains a minimal Gemini-style tokenizer workflow using SentencePiece:

- `train_tokenizer_gemini.py` trains a tokenizer from `corpus.txt`.
- `use_tokenizer_gemini.py` loads the trained model and encodes text.

## Setup

Install dependencies (from this folder):

- `pip install -r requirements.txt`

## Train the tokenizer

Run with defaults (uses `corpus.txt`, outputs `gemini_style.model` and `gemini_style.vocab`):

- `python train_tokenizer_gemini.py`

Optional arguments:

- `--corpus` Path to training corpus
- `--model-prefix` Output model prefix (no extension)
- `--vocab-size` Vocabulary size (default: 80)
- `--model-type` `unigram`, `bpe`, `word`, `char`
- `--character-coverage` Character coverage (default: 0.9995)

Example:

- `python train_tokenizer_gemini.py --vocab-size 320 --model-prefix gemini_style_custom`

## Use the tokenizer

Run with defaults (uses `gemini_style.model` and a sample sentence):

- `python use_tokenizer_gemini.py`

Optional arguments:

- `--model` Path to the `.model` file
- `--text` Input text to tokenize

Example:

- `python use_tokenizer_gemini.py --text "Tokenizer sanity check."`

## Notes

- The scripts use relative paths (no hardcoded absolute paths).
- No secrets are required; no `.env` file is needed for this workflow.
