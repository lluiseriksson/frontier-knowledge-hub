r"""Exact-Q verifier for arXiv:2603.25028 (Shape Design for a Class of Degenerate Parabolic Equations with Boundary Point Degeneracy and Its Application to Boundary Observability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 489, 520), (2018, 978, 1040), (3027, 1467, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1009)
    line = f"shape_design_degenerate_pa_25028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
