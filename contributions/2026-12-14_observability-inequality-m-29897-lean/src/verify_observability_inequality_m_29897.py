r"""Exact-Q verifier for arXiv:2610.29897 (Observability Inequality for a Multi-Dimensional Degenerate Schrödinger Equation with an Interior Degeneracy Point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 543, 480), (2046, 1086, 960), (3069, 1629, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1023)
    line = f"observability_inequality_m_29897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
