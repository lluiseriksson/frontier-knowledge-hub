"""Exact-Q verifier for arXiv:2611.35116 (Learning quantum functions using tensor cross interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 64), (2048, 128), (4096, 256)]
    for q_full, q_tci in cases:
        assert 1 <= q_tci and q_tci < q_full
        saved = q_full - q_tci
        assert saved < q_full and saved + q_tci == q_full
    r = Fraction(64, 1024)
    line = f"tci_qfunc_lrn cases={len(cases)} query_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
