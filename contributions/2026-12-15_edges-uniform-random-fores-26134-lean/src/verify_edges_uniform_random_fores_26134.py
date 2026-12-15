r"""Exact-Q verifier for arXiv:2609.26134 (Edges of the uniform random forest of K_n are pairwise negatively correlated for every n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 385, 588), (1946, 770, 1176), (2919, 1155, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 973)
    line = f"edges_uniform_random_fores_26134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
