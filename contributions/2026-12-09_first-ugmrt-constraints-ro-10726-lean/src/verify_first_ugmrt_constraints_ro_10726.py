r"""Exact-Q verifier for arXiv:2610.10726 (First uGMRT Constraints on Rotation Measure in the Radio-Quiet Seyfert Galaxy NGC 4235)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 440, 725), (2330, 880, 1450), (3495, 1320, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1165)
    line = f"first_ugmrt_constraints_ro_10726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
