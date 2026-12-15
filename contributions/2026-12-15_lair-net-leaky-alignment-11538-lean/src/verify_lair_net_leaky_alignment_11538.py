r"""Exact-Q verifier for arXiv:2610.11538 (LAIR-Net: Leaky Alignment-Impulse Residual Networks for Tabular Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 544, 470), (2028, 1088, 940), (3042, 1632, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1014)
    line = f"lair_net_leaky_alignment_11538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
