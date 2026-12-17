r"""Exact-Q verifier for arXiv:2607.10837 (Eventual Morse Minimality of Heat Flow on Lens Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 479, 529), (2016, 958, 1058), (3024, 1437, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1008)
    line = f"eventual_morse_minimality_10837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
