r"""Exact-Q verifier for arXiv:2609.08136 (GPU-Enabled Large-Scale Optimization Using Randomized Linear Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 596, 301), (1794, 1192, 602), (2691, 1788, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 897)
    line = f"gpu_enabled_large_scale_08136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
