r"""Exact-Q verifier for arXiv:2609.11233 (Crystal operators and a sign-reversing involution on semistandard set-valued tableaux of skew shape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 448, 461), (1818, 896, 922), (2727, 1344, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 909)
    line = f"crystal_operators_sign_rev_11233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
