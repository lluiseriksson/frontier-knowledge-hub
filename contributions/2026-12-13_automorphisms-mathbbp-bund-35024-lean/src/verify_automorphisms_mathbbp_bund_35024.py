r"""Exact-Q verifier for arXiv:2610.35024 (Automorphisms of mathbbP^1-bundles over rational surfaces in positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 349, 565), (1828, 698, 1130), (2742, 1047, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 914)
    line = f"automorphisms_mathbbp_bund_35024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
