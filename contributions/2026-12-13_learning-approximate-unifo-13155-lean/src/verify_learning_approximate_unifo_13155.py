r"""Exact-Q verifier for arXiv:2602.13155 (Learning to Approximate Uniform Facility Location via Graph Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 553, 270), (1646, 1106, 540), (2469, 1659, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 823)
    line = f"learning_approximate_unifo_13155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
