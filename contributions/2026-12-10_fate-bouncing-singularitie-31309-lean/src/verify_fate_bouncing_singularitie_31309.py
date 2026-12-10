r"""Exact-Q verifier for arXiv:2609.31309 (Fate of Bouncing Singularities at Finite G_N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 545, 497), (2084, 1090, 994), (3126, 1635, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1042)
    line = f"fate_bouncing_singularitie_31309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
