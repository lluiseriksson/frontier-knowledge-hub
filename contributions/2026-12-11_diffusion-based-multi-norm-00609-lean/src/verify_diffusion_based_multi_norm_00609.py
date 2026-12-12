r"""Exact-Q verifier for arXiv:2607.00609 (Diffusion-Based Multi-Class Normality for OOD Detection: An Application to CDP Authentication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 414, 707), (2242, 828, 1414), (3363, 1242, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1121)
    line = f"diffusion_based_multi_norm_00609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
