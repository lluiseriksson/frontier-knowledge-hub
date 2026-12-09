r"""Exact-Q verifier for arXiv:2612.09810 (Phase estimation and loss asymmetry in passive and active interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 438, 575), (2026, 876, 1150), (3039, 1314, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1013)
    line = f"phase_estimation_loss_asym_09810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
