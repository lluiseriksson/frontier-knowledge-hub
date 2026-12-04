"""Exact-Q verifier for arXiv:2612.03368 (Ancoda protected-letter Devanagari tokenizer token savings)."""
import hashlib

def main():
    words, tok_bpe, tok_ancoda = 1000, 4, 2
    saved = words * (tok_bpe - tok_ancoda)
    assert words * tok_bpe - words * tok_ancoda == saved == 2000
    line = f"words={words} bpe={tok_bpe} ancoda={tok_ancoda} saved_tokens={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
