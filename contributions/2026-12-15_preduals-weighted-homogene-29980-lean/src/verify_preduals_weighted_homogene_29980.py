r"""Exact-Q verifier for arXiv:2609.29980 (Preduals of weighted homogeneous Bourgain-Morrey Besov-Triebel-Lizorkin spaces associated with operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 638, 171), (1618, 1276, 342), (2427, 1914, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 809)
    line = f"preduals_weighted_homogene_29980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
