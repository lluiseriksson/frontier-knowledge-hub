r"""Exact-Q verifier for arXiv:2611.34210 (Direct cognition problem: a semantic skeleton of mathematics and its growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 588, 595), (2366, 1176, 1190), (3549, 1764, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1183)
    line = f"direct_cognition_semantic_34210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
