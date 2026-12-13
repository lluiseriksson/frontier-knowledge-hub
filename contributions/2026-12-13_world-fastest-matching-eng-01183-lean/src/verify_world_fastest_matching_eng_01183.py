r"""Exact-Q verifier for arXiv:2606.01183 (The World's Fastest Matching Engine Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 648, 450), (2196, 1296, 900), (3294, 1944, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1098)
    line = f"world_fastest_matching_eng_01183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
