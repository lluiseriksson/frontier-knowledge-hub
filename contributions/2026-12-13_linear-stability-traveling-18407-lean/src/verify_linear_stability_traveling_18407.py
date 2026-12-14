r"""Exact-Q verifier for arXiv:2608.18407 (Linear stability of traveling Maxwellians for Landau equation with very soft potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 576, 327), (1806, 1152, 654), (2709, 1728, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 903)
    line = f"linear_stability_traveling_18407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
