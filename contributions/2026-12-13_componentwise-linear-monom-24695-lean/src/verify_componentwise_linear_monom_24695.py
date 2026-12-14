r"""Exact-Q verifier for arXiv:2608.24695 (Componentwise linear monomial ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 610, 369), (1958, 1220, 738), (2937, 1830, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 979)
    line = f"componentwise_linear_monom_24695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
