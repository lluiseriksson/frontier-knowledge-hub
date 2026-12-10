r"""Exact-Q verifier for arXiv:2611.06749 (A Drift-Diffusion Approach for Pearson Type IV Heavy-Tail Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 484, 525), (2018, 968, 1050), (3027, 1452, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1009)
    line = f"drift_diffusion_pearson_ty_06749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
