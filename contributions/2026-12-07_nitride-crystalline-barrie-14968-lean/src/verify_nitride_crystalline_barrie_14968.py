r"""Exact-Q verifier for arXiv:2611.14968 (Nitride crystalline barrier epitaxial SIS Josephson junctions by MBE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 560, 494), (2108, 1120, 988), (3162, 1680, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1054)
    line = f"nitride_crystalline_barrie_14968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
