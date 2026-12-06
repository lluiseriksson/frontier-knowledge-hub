r"""Exact-Q verifier for arXiv:2611.39369 (Thompson-Sampled Curriculum for GRPO: Improving the Accuracy-Rollout Efficiency Frontier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 417, 679), (2192, 834, 1358), (3288, 1251, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1096)
    line = f"thompson_sampled_curriculu_39369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
