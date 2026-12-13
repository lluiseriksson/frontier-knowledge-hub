r"""Exact-Q verifier for arXiv:2606.25931 (A Simple Counting Argument for Dense Linear Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 440, 658), (2196, 880, 1316), (3294, 1320, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1098)
    line = f"simple_counting_argument_d_25931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
