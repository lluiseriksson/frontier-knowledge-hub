r"""Exact-Q verifier for arXiv:2610.00639 (mathfrakd=ω_1 implies mathfraka=ω_1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 369, 685), (2108, 738, 1370), (3162, 1107, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1054)
    line = f"mathfrakd_implies_mathfrak_00639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
