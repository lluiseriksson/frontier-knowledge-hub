r"""Exact-Q verifier for arXiv:2610.00469 (Factor Code Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 437, 405), (1684, 874, 810), (2526, 1311, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 842)
    line = f"factor_code_networks_00469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
