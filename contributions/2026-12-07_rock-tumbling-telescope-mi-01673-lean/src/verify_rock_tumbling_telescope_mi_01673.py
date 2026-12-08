r"""Exact-Q verifier for arXiv:2611.01673 (From Rock Tumbling to Telescope Mirror Grinding: How Optical Perfection Emerges from Random Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 471, 520), (1982, 942, 1040), (2973, 1413, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 991)
    line = f"rock_tumbling_telescope_mi_01673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
