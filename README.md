# Gemini-Style SentencePiece Tokenizer Lab

**Resume-ready name:** Gemini‑Style SentencePiece Tokenizer Lab

**Summary:**
Built a lightweight, Gemini‑style tokenizer pipeline to learn, experiment, and validate subword tokenization behavior. The workflow trains a SentencePiece model on raw corpus data and inspects deterministic, Unicode‑native token splits optimized for multilingual and code‑heavy inputs.

**Tech stack:**
- Python
- SentencePiece

**Use case:**
Design and evaluate a tokenizer for multilingual + code‑mixed text where whitespace is unreliable and tokenization must remain deterministic.

**Strategy:**
Train a subword model directly on raw text (no normalization) to preserve real‑world patterns, then validate token splits and cost sensitivity by varying vocab size and model type.

**Workflow (linear flowchart):**
Corpus (raw text) → SentencePiece training (Unigram/BPE) → Model + vocab artifacts → Tokenize sample inputs → Inspect token splits and limits

**SentencePiece — what & why:**
SentencePiece is a Unicode‑native subword tokenizer (Unigram/BPE) that treats whitespace as a symbol and avoids language‑specific rules. It’s chosen for deterministic behavior, multilingual robustness, and clean handling of code‑mixed text—aligning with Gemini‑style objectives.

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
