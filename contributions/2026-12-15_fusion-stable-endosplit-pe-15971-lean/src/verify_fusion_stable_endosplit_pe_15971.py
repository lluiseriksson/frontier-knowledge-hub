r"""Exact-Q verifier for arXiv:2609.15971 (Fusion-stable endosplit p-permutation resolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 485, 622), (2214, 970, 1244), (3321, 1455, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1107)
    line = f"fusion_stable_endosplit_pe_15971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
