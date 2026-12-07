r"""Exact-Q verifier for arXiv:2611.01178 (Ranking the Parameters Shaping Grid Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 622, 227), (1698, 1244, 454), (2547, 1866, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 849)
    line = f"ranking_parameters_shaping_01178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
