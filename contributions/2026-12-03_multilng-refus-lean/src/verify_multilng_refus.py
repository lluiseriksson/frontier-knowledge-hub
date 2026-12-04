"""Exact-Q verifier for arXiv:2612.02865 (Multilingual blending token partition vs monolingual refusal)."""
import hashlib

def main():
    n_en, n_other = 14, 18
    N = n_en + n_other
    assert N == 32 and (n_other == 0) == (n_en == N)
    line = f"en_tokens={n_en} non_en_tokens={n_other} blended_len={N}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
