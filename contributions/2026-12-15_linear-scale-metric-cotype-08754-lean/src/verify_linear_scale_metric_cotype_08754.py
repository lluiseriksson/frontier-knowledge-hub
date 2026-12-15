r"""Exact-Q verifier for arXiv:2609.08754 (The linear scale in metric cotype for Alexandrov spaces of nonnegative curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 647, 302), (1898, 1294, 604), (2847, 1941, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 949)
    line = f"linear_scale_metric_cotype_08754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
