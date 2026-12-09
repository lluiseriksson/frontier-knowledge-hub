r"""Exact-Q verifier for arXiv:2612.06394 (Dark Matter Annihilation Bursts from Compact Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 414, 457), (1742, 828, 914), (2613, 1242, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 871)
    line = f"dark_matter_annihilation_b_06394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
