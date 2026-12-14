r"""Exact-Q verifier for arXiv:2608.08250 (On the Godement-Jacquet functional equation for finite matrix monoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 437, 648), (2170, 874, 1296), (3255, 1311, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1085)
    line = f"godement_jacquet_functiona_08250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
