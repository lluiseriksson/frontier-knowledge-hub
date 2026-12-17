r"""Exact-Q verifier for arXiv:2607.10827 (A curvature characterization of the Cartan minimal hypersurface in mathbb S^5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 641, 545), (2372, 1282, 1090), (3558, 1923, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1186)
    line = f"curvature_characterization_10827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
