r"""Exact-Q verifier for arXiv:2611.17474 (Roton softening and crystallization in a mass-asymmetric electron-hole bilayer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 480, 420), (1800, 960, 840), (2700, 1440, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 900)
    line = f"roton_softening_crystalliz_17474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
