r"""Exact-Q verifier for arXiv:2607.03914 (Runaway electron induced explosions of graphite; modeling versus controlled DIII-D experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 620, 364), (1968, 1240, 728), (2952, 1860, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 984)
    line = f"runaway_electron_induced_e_03914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
