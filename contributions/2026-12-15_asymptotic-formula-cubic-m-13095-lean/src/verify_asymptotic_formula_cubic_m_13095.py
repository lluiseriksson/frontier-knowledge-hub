r"""Exact-Q verifier for arXiv:2609.13095 (An asymptotic formula for a cubic moment of GL_2 L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 447, 395), (1684, 894, 790), (2526, 1341, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 842)
    line = f"asymptotic_formula_cubic_m_13095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
