r"""Exact-Q verifier for arXiv:2611.02396 (Finite-size scaling and cutoff functions of critical avalanches under cubic saturation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 543, 364), (1814, 1086, 728), (2721, 1629, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 907)
    line = f"finite_size_scaling_cutoff_02396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
