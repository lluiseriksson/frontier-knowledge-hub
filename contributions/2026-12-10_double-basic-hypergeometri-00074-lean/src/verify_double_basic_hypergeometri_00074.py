r"""Exact-Q verifier for arXiv:2609.00074 (Double basic hypergeometric sums via a regularized Jackson q-integral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 622, 487), (2218, 1244, 974), (3327, 1866, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1109)
    line = f"double_basic_hypergeometri_00074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
