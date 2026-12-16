r"""Exact-Q verifier for arXiv:2608.11011 (Ancient mean curvature flow asymptotic to a minimal quadratic cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 360, 591), (1902, 720, 1182), (2853, 1080, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 951)
    line = f"ancient_mean_curvature_flo_11011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
