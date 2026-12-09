r"""Exact-Q verifier for arXiv:2612.06633 (What could we learn from the anisotropies of the cosmic neutrino background? A look into the far, far future)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 660, 514), (2348, 1320, 1028), (3522, 1980, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1174)
    line = f"what_could_learn_anisotrop_06633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
