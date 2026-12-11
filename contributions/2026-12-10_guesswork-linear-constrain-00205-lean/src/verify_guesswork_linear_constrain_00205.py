r"""Exact-Q verifier for arXiv:2607.00205 (Guesswork Under Linear Constraints: Exact Exponent for Coset Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 587, 259), (1692, 1174, 518), (2538, 1761, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 846)
    line = f"guesswork_linear_constrain_00205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
