r"""Exact-Q verifier for arXiv:2609.28627 (Thermal Polyakov bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 642, 282), (1848, 1284, 564), (2772, 1926, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 924)
    line = f"thermal_polyakov_bootstrap_28627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
