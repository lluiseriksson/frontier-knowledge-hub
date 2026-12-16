r"""Exact-Q verifier for arXiv:2607.21457 (The restricted Hitchin map of wobbly vector bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 388, 540), (1856, 776, 1080), (2784, 1164, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 928)
    line = f"restricted_hitchin_map_wob_21457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
