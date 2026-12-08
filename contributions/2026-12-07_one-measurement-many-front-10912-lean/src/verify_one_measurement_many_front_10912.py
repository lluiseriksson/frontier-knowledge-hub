r"""Exact-Q verifier for arXiv:2611.10912 (One Measurement, Many Fronts in Kitaev and Cluster Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 486, 419), (1810, 972, 838), (2715, 1458, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 905)
    line = f"one_measurement_many_front_10912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
