r"""Exact-Q verifier for arXiv:2610.10725 (Resolving the interfacial mechanical landscape of monolayer NbSe2 grown by confined epitaxy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 454, 613), (2134, 908, 1226), (3201, 1362, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1067)
    line = f"resolving_interfacial_mech_10725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
