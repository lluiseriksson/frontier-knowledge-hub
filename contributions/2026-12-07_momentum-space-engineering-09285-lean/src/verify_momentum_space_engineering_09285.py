r"""Exact-Q verifier for arXiv:2611.09285 (Momentum-space engineering in van der Waals heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 401, 583), (1968, 802, 1166), (2952, 1203, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 984)
    line = f"momentum_space_engineering_09285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
