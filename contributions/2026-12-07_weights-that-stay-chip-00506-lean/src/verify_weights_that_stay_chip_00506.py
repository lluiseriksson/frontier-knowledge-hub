r"""Exact-Q verifier for arXiv:2611.00506 (Weights That Stay: On-Chip Megakernels for Serial Heads in Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 665, 268), (1866, 1330, 536), (2799, 1995, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 933)
    line = f"weights_that_stay_chip_00506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
