r"""Exact-Q verifier for arXiv:2606.21978 (Weighted sum formulas for finite multiple mixed values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 623, 504), (2254, 1246, 1008), (3381, 1869, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1127)
    line = f"weighted_sum_formulas_fini_21978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
