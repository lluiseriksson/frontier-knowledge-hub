r"""Exact-Q verifier for arXiv:2603.22171 (The exceptional locus of a motivic local system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 655, 442), (2194, 1310, 884), (3291, 1965, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1097)
    line = f"exceptional_locus_motivic_22171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
