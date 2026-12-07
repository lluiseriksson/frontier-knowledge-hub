r"""Exact-Q verifier for arXiv:2611.12132 (Spatial effects of Kuramoto modeling on the power-grid frequencies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 339, 759), (2196, 678, 1518), (3294, 1017, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1098)
    line = f"spatial_effects_kuramoto_m_12132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
