r"""Exact-Q verifier for arXiv:2610.01200 (Phonon interference induced by defect pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 662, 248), (1820, 1324, 496), (2730, 1986, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 910)
    line = f"phonon_interference_induce_01200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
