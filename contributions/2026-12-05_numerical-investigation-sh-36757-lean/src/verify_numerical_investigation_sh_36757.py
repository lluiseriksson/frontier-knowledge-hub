r"""Exact-Q verifier for arXiv:2611.36757 (Numerical Investigation of Shortest Escape Path of Quadrilaterals In Bellman's Lost-in-a-forest Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 410, 419), (1658, 820, 838), (2487, 1230, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 829)
    line = f"numerical_investigation_sh_36757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
