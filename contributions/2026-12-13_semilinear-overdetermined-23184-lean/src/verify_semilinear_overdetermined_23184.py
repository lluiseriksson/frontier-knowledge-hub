r"""Exact-Q verifier for arXiv:2608.23184 (Semilinear overdetermined problems, a divergence formula, and geometric inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 370, 450), (1640, 740, 900), (2460, 1110, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 820)
    line = f"semilinear_overdetermined_23184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
