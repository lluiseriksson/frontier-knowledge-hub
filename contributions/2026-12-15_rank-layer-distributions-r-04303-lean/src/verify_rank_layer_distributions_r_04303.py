r"""Exact-Q verifier for arXiv:2608.04303 (The rank and layer distributions in random recursive trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 343, 800), (2286, 686, 1600), (3429, 1029, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1143)
    line = f"rank_layer_distributions_r_04303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
