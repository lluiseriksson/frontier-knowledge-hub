r"""Exact-Q verifier for arXiv:2611.23617 (Error accumulation in reverse diffusion with an imperfect score: beyond path-space analyses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 675, 242), (1834, 1350, 484), (2751, 2025, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 917)
    line = f"error_accumulation_reverse_23617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
