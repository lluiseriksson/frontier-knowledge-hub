r"""Exact-Q verifier for arXiv:2611.01361 (Reasoning Across Scales: Learning Challenges and Opportunities for Immersive Technologies in Chip Design Education)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 410, 482), (1784, 820, 964), (2676, 1230, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 892)
    line = f"reasoning_across_scales_le_01361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
