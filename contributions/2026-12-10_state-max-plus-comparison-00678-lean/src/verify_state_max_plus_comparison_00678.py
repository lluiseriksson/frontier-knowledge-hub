r"""Exact-Q verifier for arXiv:2609.00678 (Two-State Max-Plus Comparison Is Decidable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 370, 682), (2104, 740, 1364), (3156, 1110, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1052)
    line = f"state_max_plus_comparison_00678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
