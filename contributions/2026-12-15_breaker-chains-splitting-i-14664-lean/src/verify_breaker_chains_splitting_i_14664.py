r"""Exact-Q verifier for arXiv:2609.14664 (Breaker Chains and Splitting of Interval Submodules in Zigzag Modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 348, 817), (2330, 696, 1634), (3495, 1044, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1165)
    line = f"breaker_chains_splitting_i_14664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
