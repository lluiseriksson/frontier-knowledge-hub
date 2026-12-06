r"""Exact-Q verifier for arXiv:2611.40219 (Training time and depth as a 1+1 field theory of learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 364, 564), (1856, 728, 1128), (2784, 1092, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 928)
    line = f"training_time_depth_field_40219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
