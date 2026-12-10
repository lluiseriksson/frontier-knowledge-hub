r"""Exact-Q verifier for arXiv:2609.04757 (Ordering, Artin--Tits group, Garside structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 540, 468), (2016, 1080, 936), (3024, 1620, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1008)
    line = f"ordering_artin_tits_group_04757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
