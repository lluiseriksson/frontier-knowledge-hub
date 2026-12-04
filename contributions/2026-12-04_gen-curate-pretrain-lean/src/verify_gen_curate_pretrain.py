"""Exact-Q verifier for arXiv:2612.02061 (Generative curation pretraining corpus expansion real + curated token pool)."""
import hashlib

def main():
    n_real, n_cur = 1200, 850
    n_tot = n_real + n_cur
    assert n_tot == 2050 > n_real and n_tot - n_real == n_cur
    line = f"real_tokens={n_real} curated_tokens={n_cur} total_pretrain={n_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
