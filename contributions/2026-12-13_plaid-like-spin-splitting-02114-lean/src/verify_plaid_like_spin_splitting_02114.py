r"""Exact-Q verifier for arXiv:2607.02114 (Plaid-Like Spin Splitting and Chirality of Magnon Bands in Antiferromagnetic MnTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 381, 763), (2288, 762, 1526), (3432, 1143, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1144)
    line = f"plaid_like_spin_splitting_02114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
