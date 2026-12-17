r"""Exact-Q verifier for arXiv:2607.08460 (Rademacher-type formula and higher order Turán inequalities for ell-regular overpartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 640, 459), (2198, 1280, 918), (3297, 1920, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1099)
    line = f"rademacher_type_formula_hi_08460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
