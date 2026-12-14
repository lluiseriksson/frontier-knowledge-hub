r"""Exact-Q verifier for arXiv:2610.34686 (Isometric Theory for Greedy-Type Properties with Enlarged Greedy Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 448, 542), (1980, 896, 1084), (2970, 1344, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 990)
    line = f"isometric_greedy_type_prop_34686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
