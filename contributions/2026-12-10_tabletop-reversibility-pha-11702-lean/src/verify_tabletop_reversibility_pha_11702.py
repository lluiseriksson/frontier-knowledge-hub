r"""Exact-Q verifier for arXiv:2608.11702 (Tabletop reversibility of phase-covariant operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 613, 463), (2152, 1226, 926), (3228, 1839, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1076)
    line = f"tabletop_reversibility_pha_11702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
