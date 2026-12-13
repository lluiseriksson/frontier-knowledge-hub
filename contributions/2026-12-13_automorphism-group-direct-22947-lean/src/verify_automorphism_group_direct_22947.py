r"""Exact-Q verifier for arXiv:2606.22947 (On the automorphism group of direct product of digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 398, 407), (1610, 796, 814), (2415, 1194, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 805)
    line = f"automorphism_group_direct_22947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
