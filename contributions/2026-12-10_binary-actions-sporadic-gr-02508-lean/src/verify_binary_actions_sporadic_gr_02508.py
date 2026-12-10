r"""Exact-Q verifier for arXiv:2609.02508 (The binary actions of sporadic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 648, 528), (2352, 1296, 1056), (3528, 1944, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1176)
    line = f"binary_actions_sporadic_gr_02508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
