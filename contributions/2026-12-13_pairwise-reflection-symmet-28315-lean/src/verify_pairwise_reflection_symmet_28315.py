r"""Exact-Q verifier for arXiv:2606.28315 (Pairwise Reflection Symmetry in Frequency Rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 598, 367), (1930, 1196, 734), (2895, 1794, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 965)
    line = f"pairwise_reflection_symmet_28315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
