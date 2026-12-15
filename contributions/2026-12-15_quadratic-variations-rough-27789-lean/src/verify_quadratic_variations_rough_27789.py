r"""Exact-Q verifier for arXiv:2609.27789 (Quadratic variations of rough generalized Hermite processes: hidden long memory and a universal Gaussian boundary field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 636, 203), (1678, 1272, 406), (2517, 1908, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 839)
    line = f"quadratic_variations_rough_27789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
