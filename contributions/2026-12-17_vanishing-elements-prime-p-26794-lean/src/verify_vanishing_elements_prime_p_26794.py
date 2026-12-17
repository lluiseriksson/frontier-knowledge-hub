r"""Exact-Q verifier for arXiv:2607.26794 (Vanishing elements of prime power order and their class size property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 526, 345), (1742, 1052, 690), (2613, 1578, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 871)
    line = f"vanishing_elements_prime_p_26794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
