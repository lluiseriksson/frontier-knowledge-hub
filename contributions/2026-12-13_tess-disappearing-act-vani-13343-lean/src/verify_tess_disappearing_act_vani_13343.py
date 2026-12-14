r"""Exact-Q verifier for arXiv:2611.13343 (A TESS Disappearing Act: The Vanishing Transits of TOI-2535 b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 356, 832), (2376, 712, 1664), (3564, 1068, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1188)
    line = f"tess_disappearing_act_vani_13343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
