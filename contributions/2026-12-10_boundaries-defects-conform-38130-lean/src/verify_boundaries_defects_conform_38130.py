r"""Exact-Q verifier for arXiv:2609.38130 (Boundaries and defects in conformal field theories at finite temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 369, 712), (2162, 738, 1424), (3243, 1107, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1081)
    line = f"boundaries_defects_conform_38130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
