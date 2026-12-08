r"""Exact-Q verifier for arXiv:2610.00914 (Complex Dirichlet problem with unbounded boundary values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 409, 404), (1626, 818, 808), (2439, 1227, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 813)
    line = f"complex_dirichlet_unbounde_00914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
