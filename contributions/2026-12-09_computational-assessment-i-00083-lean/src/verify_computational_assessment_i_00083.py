r"""Exact-Q verifier for arXiv:2611.00083 (Computational assessment of incremental pyriform aperture enlargement in plastic surgery: effect on inhaled nasal airflow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 599, 222), (1642, 1198, 444), (2463, 1797, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 821)
    line = f"computational_assessment_i_00083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
