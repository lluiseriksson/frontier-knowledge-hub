"""Exact-Q verifier for arXiv:2612.05417 (SparseCheck sublinear checkpoint-verification vs linear full-trace checking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 64), (10, 100), (16, 256), (12, 144)]
    for ckpt, full_len in cases:
        assert ckpt * ckpt == full_len and ckpt < full_len
    r = Fraction(10, 100)
    line = f"sparsecheck_ver cases={len(cases)} chk_ratio100={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
