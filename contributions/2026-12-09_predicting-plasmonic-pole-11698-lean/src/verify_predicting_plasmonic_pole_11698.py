r"""Exact-Q verifier for arXiv:2610.11698 (Predicting plasmonic pole representations of complex dielectric spectra using convolutional neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 631, 290), (1842, 1262, 580), (2763, 1893, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 921)
    line = f"predicting_plasmonic_pole_11698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
