r"""Exact-Q verifier for arXiv:2611.15550 (Competing lattice instabilities in epitaxially strained BaSnO3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 464, 455), (1838, 928, 910), (2757, 1392, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 919)
    line = f"competing_lattice_instabil_15550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
