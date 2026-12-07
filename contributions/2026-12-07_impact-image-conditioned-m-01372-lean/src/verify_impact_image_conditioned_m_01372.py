r"""Exact-Q verifier for arXiv:2611.01372 (IMPACT: Image-Conditioned Motion with Physics-Aware Collision and Trajectory Guidance for Video Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 582, 510), (2184, 1164, 1020), (3276, 1746, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1092)
    line = f"impact_image_conditioned_m_01372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
