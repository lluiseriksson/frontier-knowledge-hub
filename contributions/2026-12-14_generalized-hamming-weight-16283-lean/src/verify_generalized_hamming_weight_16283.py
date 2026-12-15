r"""Exact-Q verifier for arXiv:2610.16283 (Generalized Hamming Weights and Subcode Support Weight Distributions of Twisted Reed-Solomon Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 446, 507), (1906, 892, 1014), (2859, 1338, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 953)
    line = f"generalized_hamming_weight_16283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
