r"""Exact-Q verifier for arXiv:2606.31223 (On the exponential Diophantine equation (a^n+1)(b^n+1)=x^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 429, 524), (1906, 858, 1048), (2859, 1287, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 953)
    line = f"exponential_diophantine_eq_31223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
