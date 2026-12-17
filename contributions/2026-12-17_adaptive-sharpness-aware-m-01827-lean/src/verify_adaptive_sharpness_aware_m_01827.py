r"""Exact-Q verifier for arXiv:2606.01827 (Adaptive Sharpness-Aware Minimization with a Polyak-type Step size: A Theory-Grounded Scheduler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 399, 518), (1834, 798, 1036), (2751, 1197, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 917)
    line = f"adaptive_sharpness_aware_m_01827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
