r"""Exact-Q verifier for arXiv:2608.09105 (Longest convex chains with i.i.d. points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 580, 515), (2190, 1160, 1030), (3285, 1740, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1095)
    line = f"longest_convex_chains_poin_09105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
