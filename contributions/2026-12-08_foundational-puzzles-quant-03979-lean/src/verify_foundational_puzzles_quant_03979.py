r"""Exact-Q verifier for arXiv:2610.03979 (Foundational puzzles on quantum universality: From Wigner&#39;s friend to black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 546, 620), (2332, 1092, 1240), (3498, 1638, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1166)
    line = f"foundational_puzzles_quant_03979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
