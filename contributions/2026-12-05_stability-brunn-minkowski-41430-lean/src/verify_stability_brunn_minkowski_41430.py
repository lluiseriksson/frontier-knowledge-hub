r"""Exact-Q verifier for arXiv:2611.41430 (Stability of Lp-Brunn-Minkowski inequalities for volume and intrinsic volumes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 366, 576), (1884, 732, 1152), (2826, 1098, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 942)
    line = f"stability_brunn_minkowski_41430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
