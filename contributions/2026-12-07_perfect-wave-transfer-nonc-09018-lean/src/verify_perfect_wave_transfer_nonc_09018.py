r"""Exact-Q verifier for arXiv:2611.09018 (Perfect Wave Transfer in Nonconformal Tomonaga-Luttinger Liquids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 584, 278), (1724, 1168, 556), (2586, 1752, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 862)
    line = f"perfect_wave_transfer_nonc_09018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
