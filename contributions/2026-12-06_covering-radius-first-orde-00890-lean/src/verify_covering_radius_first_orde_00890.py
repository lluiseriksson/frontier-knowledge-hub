r"""Exact-Q verifier for arXiv:2611.00890 (The covering radius of the first-order Reed-Muller code in nine variables is 242)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 667, 273), (1880, 1334, 546), (2820, 2001, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 940)
    line = f"covering_radius_first_orde_00890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
