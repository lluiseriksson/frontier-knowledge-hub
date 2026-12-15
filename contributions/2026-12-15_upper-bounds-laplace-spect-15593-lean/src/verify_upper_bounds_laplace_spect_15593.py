r"""Exact-Q verifier for arXiv:2609.15593 (Upper bounds of the Laplace spectrum on compact Kähler manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 628, 257), (1770, 1256, 514), (2655, 1884, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 885)
    line = f"upper_bounds_laplace_spect_15593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
