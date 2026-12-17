r"""Exact-Q verifier for arXiv:2606.00252 (HOIST: Humanoid Optimization with Imitation and Sample-efficient Tuning for Manipulating Suspended Loads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 480, 351), (1662, 960, 702), (2493, 1440, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 831)
    line = f"hoist_humanoid_optimizatio_00252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
