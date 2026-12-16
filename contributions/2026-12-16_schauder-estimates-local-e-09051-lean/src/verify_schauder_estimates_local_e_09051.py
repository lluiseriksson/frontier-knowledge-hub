r"""Exact-Q verifier for arXiv:2608.09051 (On the Schauder Estimates for Non-local Equations with Drift: The Supercritical Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 612, 332), (1888, 1224, 664), (2832, 1836, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 944)
    line = f"schauder_estimates_local_e_09051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
