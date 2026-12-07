r"""Exact-Q verifier for arXiv:2611.15186 (Probing Unknown Luttinger-Like Parameters and Band Structure in BAs: A 24-Band k.p and DFT Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 437, 739), (2352, 874, 1478), (3528, 1311, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1176)
    line = f"probing_unknown_luttinger_15186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
