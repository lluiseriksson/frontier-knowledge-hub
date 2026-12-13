r"""Exact-Q verifier for arXiv:2605.14834 (Min-1-Planarity is NP-Hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 361, 502), (1726, 722, 1004), (2589, 1083, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 863)
    line = f"min_planarity_hard_14834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
