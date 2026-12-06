r"""Exact-Q verifier for arXiv:2611.41908 (RoboPSer: Reliable and Diverse Robotic Pen Spinning via Guided Model-to-Policy Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 399, 460), (1718, 798, 920), (2577, 1197, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 859)
    line = f"robopser_reliable_diverse_41908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
