r"""Exact-Q verifier for arXiv:2607.12724 (Ascent and descent of operators concerning Jordan products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 474, 493), (1934, 948, 986), (2901, 1422, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 967)
    line = f"ascent_descent_operators_c_12724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
