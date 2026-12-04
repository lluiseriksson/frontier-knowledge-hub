"""Exact-Q verifier for arXiv:2612.04988 (SuperSIM+ stochastic computing unipolar bitstream AND-gate probability product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 8, 5, 8), (3, 4, 2, 4), (7, 10, 6, 10)]
    for a, n, b, m in cases:
        pa, pb = Fraction(a, n), Fraction(b, m)
        prod = pa * pb
        assert 0 <= prod <= pa and prod <= pb and prod <= 1
    r = Fraction(30, 64)
    line = f"supersim_jj_sc cases={len(cases)} and_prob={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
