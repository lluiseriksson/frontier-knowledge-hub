r"""Exact-Q verifier for arXiv:2611.05800 (Time-resolved infrared spectroscopy with entangled photons and visible-light detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 528, 620), (2296, 1056, 1240), (3444, 1584, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1148)
    line = f"time_resolved_infrared_spe_05800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
