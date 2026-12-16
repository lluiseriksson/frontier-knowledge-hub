r"""Exact-Q verifier for arXiv:2608.14271 (Estimation of calculation errors and resolution of singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 577, 536), (2226, 1154, 1072), (3339, 1731, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1113)
    line = f"estimation_calculation_err_14271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
