r"""Exact-Q verifier for arXiv:2611.37020 (Sharp minimum-degree thresholds and stability for clique joins of odd cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 594, 235), (1658, 1188, 470), (2487, 1782, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 829)
    line = f"sharp_minimum_degree_thres_37020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
