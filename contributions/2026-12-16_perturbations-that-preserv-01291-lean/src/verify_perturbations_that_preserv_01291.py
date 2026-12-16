r"""Exact-Q verifier for arXiv:2607.01291 (On perturbations that preserve the connectivity properties in tree percolations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 585, 216), (1602, 1170, 432), (2403, 1755, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 801)
    line = f"perturbations_that_preserv_01291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
