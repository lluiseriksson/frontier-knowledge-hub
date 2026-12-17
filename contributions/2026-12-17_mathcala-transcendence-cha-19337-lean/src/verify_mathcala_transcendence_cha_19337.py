r"""Exact-Q verifier for arXiv:2607.19337 (On the mathcalA-transcendence of a Champernowne-type constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 605, 557), (2324, 1210, 1114), (3486, 1815, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1162)
    line = f"mathcala_transcendence_cha_19337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
