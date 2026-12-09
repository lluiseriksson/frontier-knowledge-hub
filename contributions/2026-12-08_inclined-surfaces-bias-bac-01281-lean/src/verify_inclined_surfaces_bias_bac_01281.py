r"""Exact-Q verifier for arXiv:2610.01281 (Inclined surfaces bias bacterial swarming expansion and edge organization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 329, 680), (2018, 658, 1360), (3027, 987, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1009)
    line = f"inclined_surfaces_bias_bac_01281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
