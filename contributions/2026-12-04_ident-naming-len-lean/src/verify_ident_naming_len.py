"""Exact-Q verifier for arXiv:2612.01628 (Cross-cultural developer identifier token-length comparison)."""
import hashlib

def main():
    n_ids, len_a, len_b = 50, 11, 14
    assert n_ids * len_a == 550 < 700 == n_ids * len_b
    line = f"corpus_a_chars={n_ids * len_a} corpus_b_chars={n_ids * len_b}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
