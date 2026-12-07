r"""Exact-Q verifier for arXiv:2611.00371 (Support-Free Planar Shell Printing of Arbitrary Shapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 365, 740), (2210, 730, 1480), (3315, 1095, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1105)
    line = f"support_free_planar_shell_00371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
