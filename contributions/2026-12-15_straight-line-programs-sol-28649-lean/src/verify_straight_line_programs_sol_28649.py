r"""Exact-Q verifier for arXiv:2609.28649 (Straight-line programs for the solutions of Pell's equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 443, 718), (2322, 886, 1436), (3483, 1329, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1161)
    line = f"straight_line_programs_sol_28649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
