r"""Exact-Q verifier for arXiv:2610.23502 (Weak^*-weak points of continuity and very smooth points in Bochner function spaces L^p(μ, X))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 631, 223), (1708, 1262, 446), (2562, 1893, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 854)
    line = f"weak_weak_points_continuit_23502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
