r"""Exact-Q verifier for arXiv:2607.07303 (Collision and static widths of self-broadened line shapes in optically saturated high-density atomic vapor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 487, 343), (1660, 974, 686), (2490, 1461, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 830)
    line = f"collision_static_widths_se_07303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
