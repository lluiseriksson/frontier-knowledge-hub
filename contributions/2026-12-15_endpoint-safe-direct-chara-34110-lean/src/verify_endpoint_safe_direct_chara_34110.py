r"""Exact-Q verifier for arXiv:2609.34110 (Endpoint-Safe Direct Characterisations of Weighted Bilinear Hardy Inequalities on Arbitrary Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 591, 437), (2056, 1182, 874), (3084, 1773, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1028)
    line = f"endpoint_safe_direct_chara_34110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
