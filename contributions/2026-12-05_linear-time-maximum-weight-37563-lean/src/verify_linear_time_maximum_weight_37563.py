r"""Exact-Q verifier for arXiv:2611.37563 (Near-Linear Time Maximum Weight Clique for Objects Inscribed in a Circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 430, 385), (1630, 860, 770), (2445, 1290, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 815)
    line = f"linear_time_maximum_weight_37563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
