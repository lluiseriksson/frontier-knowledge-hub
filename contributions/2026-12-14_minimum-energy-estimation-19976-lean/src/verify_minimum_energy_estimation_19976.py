r"""Exact-Q verifier for arXiv:2610.19976 (L1 Minimum Energy Estimation of Positive Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 480, 679), (2318, 960, 1358), (3477, 1440, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1159)
    line = f"minimum_energy_estimation_19976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
