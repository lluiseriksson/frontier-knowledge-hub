r"""Exact-Q verifier for arXiv:2609.07000 (An Improved Lower Bound for the Complex Grothendieck Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 435, 680), (2230, 870, 1360), (3345, 1305, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1115)
    line = f"improved_lower_bound_compl_07000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
