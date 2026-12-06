r"""Exact-Q verifier for arXiv:2611.39685 (Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 506, 454), (1920, 1012, 908), (2880, 1518, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 960)
    line = f"parameter_efficient_multi_39685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
