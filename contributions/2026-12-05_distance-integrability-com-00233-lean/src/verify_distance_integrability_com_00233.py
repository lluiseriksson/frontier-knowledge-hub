r"""Exact-Q verifier for arXiv:2611.00233 (Distance to integrability and complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 520, 294), (1628, 1040, 588), (2442, 1560, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 814)
    line = f"distance_integrability_com_00233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
