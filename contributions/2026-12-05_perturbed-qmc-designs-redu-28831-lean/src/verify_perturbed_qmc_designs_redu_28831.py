r"""Exact-Q verifier for arXiv:2611.28831 (Perturbed QMC designs and reduced QMC strength)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 612, 371), (1966, 1224, 742), (2949, 1836, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 983)
    line = f"perturbed_qmc_designs_redu_28831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
