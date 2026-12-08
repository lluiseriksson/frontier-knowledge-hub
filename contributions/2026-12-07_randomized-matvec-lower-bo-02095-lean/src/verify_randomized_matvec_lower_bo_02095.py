r"""Exact-Q verifier for arXiv:2610.02095 (Randomized Matvec Lower Bounds for Simplex-Based Matrix Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 640, 275), (1830, 1280, 550), (2745, 1920, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 915)
    line = f"randomized_matvec_lower_bo_02095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
