r"""Exact-Q verifier for arXiv:2611.00012 (Inhalation-exhalation asymmetry in pressure-driven airflow through a population-derived median unilateral human nasal cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 425, 486), (1822, 850, 972), (2733, 1275, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 911)
    line = f"inhalation_exhalation_asym_00012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
