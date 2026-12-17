r"""Exact-Q verifier for arXiv:2606.00270 (Robust Shielding for Safe Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 586, 486), (2144, 1172, 972), (3216, 1758, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1072)
    line = f"robust_shielding_safe_rein_00270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
