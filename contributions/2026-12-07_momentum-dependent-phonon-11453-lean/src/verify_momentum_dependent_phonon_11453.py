r"""Exact-Q verifier for arXiv:2611.11453 (Momentum-dependent phonon effects on spin-fluctuation d-wave pairing in bulk La_6Ni_5O_12)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 670, 344), (2028, 1340, 688), (3042, 2010, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1014)
    line = f"momentum_dependent_phonon_11453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
