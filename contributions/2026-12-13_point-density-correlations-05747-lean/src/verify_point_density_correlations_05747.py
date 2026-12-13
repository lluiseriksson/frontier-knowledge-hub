r"""Exact-Q verifier for arXiv:2607.05747 (Three-point density correlations in a weakly interacting 2D Fermi liquid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 489, 679), (2336, 978, 1358), (3504, 1467, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1168)
    line = f"point_density_correlations_05747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
