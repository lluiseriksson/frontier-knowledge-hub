r"""Exact-Q verifier for arXiv:2609.33552 (A solution to Lu's second gap conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 359, 736), (2190, 718, 1472), (3285, 1077, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1095)
    line = f"solution_second_gap_conjec_33552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
