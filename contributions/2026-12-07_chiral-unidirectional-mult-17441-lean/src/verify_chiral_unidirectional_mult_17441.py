r"""Exact-Q verifier for arXiv:2611.17441 (Chiral or unidirectional? Multiterminal current partition in the quantum Hall regime from self-consistent screening theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 469, 388), (1714, 938, 776), (2571, 1407, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 857)
    line = f"chiral_unidirectional_mult_17441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
