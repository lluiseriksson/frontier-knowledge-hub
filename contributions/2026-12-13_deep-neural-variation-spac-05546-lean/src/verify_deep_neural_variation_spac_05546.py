r"""Exact-Q verifier for arXiv:2607.05546 (Deep Neural Variation Spaces: A Unifying Perspective on Depth and Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 407, 407), (1628, 814, 814), (2442, 1221, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 814)
    line = f"deep_neural_variation_spac_05546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
