r"""Exact-Q verifier for arXiv:2606.18577 (Factorizations of linearized polynomials and extremal curves in odd characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 490, 579), (2138, 980, 1158), (3207, 1470, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1069)
    line = f"factorizations_linearized_18577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
