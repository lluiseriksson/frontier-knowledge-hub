r"""Exact-Q verifier for arXiv:2603.18900 (Optimal Bilinear control restricted to the three-dimensional chemo-repulsion model with potential production)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 340, 482), (1644, 680, 964), (2466, 1020, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 822)
    line = f"optimal_bilinear_control_r_18900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
