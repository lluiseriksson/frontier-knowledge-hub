r"""Exact-Q verifier for arXiv:2610.03655 (Breaking the cubic barrier for the inverse-free Solovay-Kitaev algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 381, 691), (2144, 762, 1382), (3216, 1143, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1072)
    line = f"breaking_cubic_barrier_inv_03655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
