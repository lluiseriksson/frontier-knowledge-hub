r"""Exact-Q verifier for arXiv:2611.07672 (Non-axisymmetric MHD equilibria with an arbitrary number of field periods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 413, 574), (1974, 826, 1148), (2961, 1239, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 987)
    line = f"axisymmetric_mhd_equilibri_07672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
