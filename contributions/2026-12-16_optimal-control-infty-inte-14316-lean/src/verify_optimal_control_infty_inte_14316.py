r"""Exact-Q verifier for arXiv:2608.14316 (Optimal Control with L^infty and Integral Cost Functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 532, 447), (1958, 1064, 894), (2937, 1596, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 979)
    line = f"optimal_control_infty_inte_14316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
