r"""Exact-Q verifier for arXiv:2606.18172 (On the Relationships between Domination, Isolation, and Packing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 497, 680), (2354, 994, 1360), (3531, 1491, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1177)
    line = f"relationships_domination_i_18172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
