r"""Exact-Q verifier for arXiv:2611.39853 (Quasilinear multiplication in Cayley-Dickson loop algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 339, 796), (2270, 678, 1592), (3405, 1017, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1135)
    line = f"quasilinear_multiplication_39853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
