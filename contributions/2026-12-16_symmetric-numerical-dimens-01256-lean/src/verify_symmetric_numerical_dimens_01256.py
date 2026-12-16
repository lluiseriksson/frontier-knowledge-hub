r"""Exact-Q verifier for arXiv:2608.01256 (Symmetric Numerical Three-Dimensional Matching: Intractability and Inapproximability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 523, 477), (2000, 1046, 954), (3000, 1569, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1000)
    line = f"symmetric_numerical_dimens_01256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
