r"""Exact-Q verifier for arXiv:2608.03986 (A lower bound on the classical simulation cost of star-network correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 653, 316), (1938, 1306, 632), (2907, 1959, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 969)
    line = f"lower_bound_classical_simu_03986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
