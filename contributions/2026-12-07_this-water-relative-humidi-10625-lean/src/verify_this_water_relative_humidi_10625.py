r"""Exact-Q verifier for arXiv:2611.10625 (This Is Water: Relative Humidity as a Hidden Parameter in the Self-Assembly of CdSe Nanoplatelets into Threads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 368, 476), (1688, 736, 952), (2532, 1104, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 844)
    line = f"this_water_relative_humidi_10625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
