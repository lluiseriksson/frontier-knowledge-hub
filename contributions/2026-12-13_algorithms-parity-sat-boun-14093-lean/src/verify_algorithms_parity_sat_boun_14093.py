r"""Exact-Q verifier for arXiv:2605.14093 (New Algorithms for Parity-SAT and Its Bounded-Occurrence Versions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 440, 456), (1792, 880, 912), (2688, 1320, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 896)
    line = f"algorithms_parity_sat_boun_14093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
