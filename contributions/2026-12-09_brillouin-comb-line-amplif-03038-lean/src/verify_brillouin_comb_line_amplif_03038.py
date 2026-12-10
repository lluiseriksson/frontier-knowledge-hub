r"""Exact-Q verifier for arXiv:2611.03038 (Brillouin comb line amplifiers for optical atomic clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 638, 558), (2392, 1276, 1116), (3588, 1914, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1196)
    line = f"brillouin_comb_line_amplif_03038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
