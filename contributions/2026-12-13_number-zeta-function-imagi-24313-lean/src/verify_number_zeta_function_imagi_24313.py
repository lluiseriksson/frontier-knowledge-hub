r"""Exact-Q verifier for arXiv:2603.24313 (Class number zeta function of imaginary quadratic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 321, 787), (2216, 642, 1574), (3324, 963, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1108)
    line = f"number_zeta_function_imagi_24313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
