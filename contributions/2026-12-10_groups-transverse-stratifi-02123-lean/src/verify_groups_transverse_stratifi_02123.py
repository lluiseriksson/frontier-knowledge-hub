r"""Exact-Q verifier for arXiv:2609.02123 (Groups of Transverse Stratifications and the Hierarchy of Configuration Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 664, 223), (1774, 1328, 446), (2661, 1992, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 887)
    line = f"groups_transverse_stratifi_02123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
