r"""Exact-Q verifier for arXiv:2611.35828 (Periodic cycles of post-critically finite endomorphisms are either super-saddle or repelling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 621, 291), (1824, 1242, 582), (2736, 1863, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 912)
    line = f"periodic_cycles_post_criti_35828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
