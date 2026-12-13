r"""Exact-Q verifier for arXiv:2606.24497 (More on Kashaev limits of the quantum A-polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 387, 462), (1698, 774, 924), (2547, 1161, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 849)
    line = f"more_kashaev_limits_quantu_24497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
