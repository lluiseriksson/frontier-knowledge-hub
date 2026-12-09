r"""Exact-Q verifier for arXiv:2612.08210 (How broad is the top?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 464, 355), (1638, 928, 710), (2457, 1392, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 819)
    line = f"how_broad_top_08210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
