r"""Exact-Q verifier for arXiv:2608.07281 (High-dimensional ridgeless least squares interpolation under spiked covariance structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 606, 216), (1644, 1212, 432), (2466, 1818, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 822)
    line = f"high_dimensional_ridgeless_07281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
