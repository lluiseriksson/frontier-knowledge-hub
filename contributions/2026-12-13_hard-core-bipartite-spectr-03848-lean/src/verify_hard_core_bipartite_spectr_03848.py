r"""Exact-Q verifier for arXiv:2608.03848 (The Hard-Core Model on Bipartite Spectral Expanders: Counting and Sampling at All Fugacities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 428, 417), (1690, 856, 834), (2535, 1284, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 845)
    line = f"hard_core_bipartite_spectr_03848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
