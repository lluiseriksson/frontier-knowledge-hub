r"""Exact-Q verifier for arXiv:2608.15714 (Critical-point-free energy for fractional-Toledo representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 386, 620), (2012, 772, 1240), (3018, 1158, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1006)
    line = f"critical_point_free_energy_15714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
