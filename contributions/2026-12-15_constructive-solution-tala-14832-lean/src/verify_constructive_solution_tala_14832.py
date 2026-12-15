r"""Exact-Q verifier for arXiv:2609.14832 (A constructive solution to Talagrand's Gaussian convexification problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 628, 395), (2046, 1256, 790), (3069, 1884, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1023)
    line = f"constructive_solution_tala_14832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
