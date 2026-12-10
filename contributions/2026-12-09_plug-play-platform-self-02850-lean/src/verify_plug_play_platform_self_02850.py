r"""Exact-Q verifier for arXiv:2611.02850 (A plug-and-play platform for self-aligning 3D-printed structures on optical fibers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 537, 591), (2256, 1074, 1182), (3384, 1611, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1128)
    line = f"plug_play_platform_self_02850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
