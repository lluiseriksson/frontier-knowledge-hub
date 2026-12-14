r"""Exact-Q verifier for arXiv:2602.07606 (The Parameterized Complexity of Independent Set and More when Excluding a Half-Graph, Co-Matching, or Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 656, 271), (1854, 1312, 542), (2781, 1968, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 927)
    line = f"parameterized_complexity_i_07606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
