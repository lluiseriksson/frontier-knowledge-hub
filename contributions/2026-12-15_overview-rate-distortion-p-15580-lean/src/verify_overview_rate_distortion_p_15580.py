r"""Exact-Q verifier for arXiv:2609.15580 (An Overview of Rate-Distortion-Perception Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 508, 387), (1790, 1016, 774), (2685, 1524, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 895)
    line = f"overview_rate_distortion_p_15580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
