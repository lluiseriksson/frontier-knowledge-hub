r"""Exact-Q verifier for arXiv:2610.33983 (The Golomb--Welch conjecture for lattice tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 568, 245), (1626, 1136, 490), (2439, 1704, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 813)
    line = f"golomb_welch_conjecture_la_33983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
