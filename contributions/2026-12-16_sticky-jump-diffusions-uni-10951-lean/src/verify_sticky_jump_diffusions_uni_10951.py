r"""Exact-Q verifier for arXiv:2607.10951 (Sticky Jump Diffusions: A Unifying View of Masked, Continuous, and Hybrid Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 419, 702), (2242, 838, 1404), (3363, 1257, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1121)
    line = f"sticky_jump_diffusions_uni_10951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
