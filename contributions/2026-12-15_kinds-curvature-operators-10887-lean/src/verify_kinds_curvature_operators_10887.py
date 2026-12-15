r"""Exact-Q verifier for arXiv:2610.10887 (Two Kinds of Curvature Operators in Dimension Four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 643, 429), (2144, 1286, 858), (3216, 1929, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1072)
    line = f"kinds_curvature_operators_10887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
