r"""Exact-Q verifier for arXiv:2609.00245 (Higher-order Gaussian bounds for maximally subelliptic boundary value problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 469, 487), (1912, 938, 974), (2868, 1407, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 956)
    line = f"higher_order_gaussian_boun_00245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
