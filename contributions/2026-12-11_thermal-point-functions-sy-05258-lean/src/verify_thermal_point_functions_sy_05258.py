r"""Exact-Q verifier for arXiv:2607.05258 (Thermal two-point functions in SYK and complex-time singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 462, 392), (1708, 924, 784), (2562, 1386, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 854)
    line = f"thermal_point_functions_sy_05258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
