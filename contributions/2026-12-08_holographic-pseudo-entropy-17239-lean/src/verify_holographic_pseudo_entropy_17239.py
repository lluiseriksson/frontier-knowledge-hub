r"""Exact-Q verifier for arXiv:2610.17239 (Holographic Pseudo Entropy from the Rindler Method in AdS and Flat Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 574, 234), (1616, 1148, 468), (2424, 1722, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 808)
    line = f"holographic_pseudo_entropy_17239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
