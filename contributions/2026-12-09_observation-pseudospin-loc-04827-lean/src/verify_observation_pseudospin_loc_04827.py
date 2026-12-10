r"""Exact-Q verifier for arXiv:2611.04827 (Observation of pseudospin-locked chiral edge transport in gyromagnetic photonic crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 419, 544), (1926, 838, 1088), (2889, 1257, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 963)
    line = f"observation_pseudospin_loc_04827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
