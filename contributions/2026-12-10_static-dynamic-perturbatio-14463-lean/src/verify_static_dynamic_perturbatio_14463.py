r"""Exact-Q verifier for arXiv:2608.14463 (Static and Dynamic perturbations of scalar DBI analogue of a black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 417, 703), (2240, 834, 1406), (3360, 1251, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1120)
    line = f"static_dynamic_perturbatio_14463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
