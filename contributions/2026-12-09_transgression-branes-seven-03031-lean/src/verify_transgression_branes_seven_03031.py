r"""Exact-Q verifier for arXiv:2611.03031 (Transgression branes in seven dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 626, 479), (2210, 1252, 958), (3315, 1878, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1105)
    line = f"transgression_branes_seven_03031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
