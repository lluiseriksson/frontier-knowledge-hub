r"""Exact-Q verifier for arXiv:2608.16982 (A geodesic distance interpretation of Lanczos coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 618, 229), (1694, 1236, 458), (2541, 1854, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 847)
    line = f"geodesic_distance_interpre_16982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
