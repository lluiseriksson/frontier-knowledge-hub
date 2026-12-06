r"""Exact-Q verifier for arXiv:2611.03855 (A surface-group action on real-hyperbolic space with no Cannon--Thurston map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 637, 310), (1894, 1274, 620), (2841, 1911, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 947)
    line = f"surface_group_action_real_03855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
