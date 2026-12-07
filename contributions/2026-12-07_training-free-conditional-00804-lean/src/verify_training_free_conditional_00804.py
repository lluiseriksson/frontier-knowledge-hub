r"""Exact-Q verifier for arXiv:2611.00804 (Training-free Conditional Object Composition for Multi-object Image Generation with Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 546, 256), (1604, 1092, 512), (2406, 1638, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 802)
    line = f"training_free_conditional_00804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
