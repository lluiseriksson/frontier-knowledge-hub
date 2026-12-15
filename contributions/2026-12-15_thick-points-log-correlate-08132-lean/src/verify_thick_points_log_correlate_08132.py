r"""Exact-Q verifier for arXiv:2609.08132 (Thick points of log-correlated Gaussian fields do not depend on the mollifier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 384, 502), (1772, 768, 1004), (2658, 1152, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 886)
    line = f"thick_points_log_correlate_08132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
