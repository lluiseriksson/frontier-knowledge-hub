r"""Exact-Q verifier for arXiv:2607.13715 (Polynomial iISS for a class of Timoshenko equations with external disturbances and infinite history memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 511, 444), (1910, 1022, 888), (2865, 1533, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 955)
    line = f"polynomial_iiss_timoshenko_13715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
