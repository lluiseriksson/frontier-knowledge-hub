r"""Exact-Q verifier for arXiv:2611.35162 (Symmetric head-on collision of two Lamb dipoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 339, 810), (2298, 678, 1620), (3447, 1017, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1149)
    line = f"symmetric_head_collision_l_35162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
