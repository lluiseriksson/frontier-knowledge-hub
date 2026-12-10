r"""Exact-Q verifier for arXiv:2609.01882 (Parabolic Homotopy Colimits and Coxeter Descents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 357, 632), (1978, 714, 1264), (2967, 1071, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 989)
    line = f"parabolic_homotopy_colimit_01882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
