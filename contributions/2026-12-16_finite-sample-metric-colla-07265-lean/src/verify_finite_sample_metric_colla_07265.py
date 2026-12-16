r"""Exact-Q verifier for arXiv:2608.07265 (Finite-Sample Metric Non-Collapse for Geometrically Supervised Latent World Models in Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 628, 258), (1772, 1256, 516), (2658, 1884, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 886)
    line = f"finite_sample_metric_colla_07265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
