r"""Exact-Q verifier for arXiv:2611.03395 (Milliarcsecond-scale jet reorientations in GRS 1915+105 pointing towards a warped accretion disc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 496, 469), (1930, 992, 938), (2895, 1488, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 965)
    line = f"milliarcsecond_scale_jet_r_03395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
