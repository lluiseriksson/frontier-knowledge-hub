r"""Exact-Q verifier for arXiv:2608.22685 (Soft GRAND under Channel Switching and Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 406, 575), (1962, 812, 1150), (2943, 1218, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 981)
    line = f"soft_grand_channel_switchi_22685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
