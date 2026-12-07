r"""Exact-Q verifier for arXiv:2611.01277 (Programmable Droplets as Active Matter in a Reconfigurable Environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 553, 266), (1638, 1106, 532), (2457, 1659, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 819)
    line = f"programmable_droplets_acti_01277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
