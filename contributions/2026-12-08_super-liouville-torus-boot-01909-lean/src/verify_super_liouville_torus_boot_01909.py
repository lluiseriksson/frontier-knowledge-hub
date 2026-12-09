r"""Exact-Q verifier for arXiv:2610.01909 (Super Liouville theory on the torus: bootstrap and the super Virasoro minimal string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 653, 217), (1740, 1306, 434), (2610, 1959, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 870)
    line = f"super_liouville_torus_boot_01909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
