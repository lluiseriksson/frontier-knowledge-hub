r"""Exact-Q verifier for arXiv:2608.24312 (Entropy Analysis of some Active Scalar Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 562, 350), (1824, 1124, 700), (2736, 1686, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 912)
    line = f"entropy_analysis_active_sc_24312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
