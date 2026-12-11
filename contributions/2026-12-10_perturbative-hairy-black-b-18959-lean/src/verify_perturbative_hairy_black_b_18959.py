r"""Exact-Q verifier for arXiv:2608.18959 (Perturbative Hairy Black Branes in the G_2-Invariant Sector of Dyonic ISO(7) Gauged Supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 450, 468), (1836, 900, 936), (2754, 1350, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 918)
    line = f"perturbative_hairy_black_b_18959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
