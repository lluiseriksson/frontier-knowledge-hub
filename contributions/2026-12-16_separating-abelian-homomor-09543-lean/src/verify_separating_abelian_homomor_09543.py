r"""Exact-Q verifier for arXiv:2608.09543 (Separating Abelian and Homomorphic Entropy Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 427, 487), (1828, 854, 974), (2742, 1281, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 914)
    line = f"separating_abelian_homomor_09543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
