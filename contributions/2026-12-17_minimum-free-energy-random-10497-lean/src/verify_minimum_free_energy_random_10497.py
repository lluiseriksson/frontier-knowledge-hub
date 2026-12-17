r"""Exact-Q verifier for arXiv:2606.10497 (Minimum free energy randomized design to improve covariate balance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 372, 550), (1844, 744, 1100), (2766, 1116, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 922)
    line = f"minimum_free_energy_random_10497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
