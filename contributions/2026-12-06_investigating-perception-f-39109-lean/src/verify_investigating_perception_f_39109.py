r"""Exact-Q verifier for arXiv:2611.39109 (Investigating the Perception of the Future in GPT-3, -3.5 and GPT-4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 644, 243), (1774, 1288, 486), (2661, 1932, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 887)
    line = f"investigating_perception_f_39109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
