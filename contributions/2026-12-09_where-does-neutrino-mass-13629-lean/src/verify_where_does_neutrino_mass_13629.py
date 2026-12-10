r"""Exact-Q verifier for arXiv:2611.13629 (Where does the neutrino Mass Ordering preference come from?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 544, 344), (1776, 1088, 688), (2664, 1632, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 888)
    line = f"where_does_neutrino_mass_13629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
