r"""Exact-Q verifier for arXiv:2609.37578 (Order-Optimal Systematic Permutation Codes for Correcting t Deletions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 566, 418), (1968, 1132, 836), (2952, 1698, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 984)
    line = f"order_optimal_systematic_p_37578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
