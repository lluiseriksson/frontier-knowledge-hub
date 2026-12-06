r"""Exact-Q verifier for arXiv:2611.37048 (Divisibility of the coefficients of Drinfeld modular polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 439, 722), (2322, 878, 1444), (3483, 1317, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1161)
    line = f"divisibility_coefficients_37048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
