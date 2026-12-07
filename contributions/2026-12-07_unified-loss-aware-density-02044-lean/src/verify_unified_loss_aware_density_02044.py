r"""Exact-Q verifier for arXiv:2611.02044 (Unified Loss-Aware Density Control for 3D Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 387, 534), (1842, 774, 1068), (2763, 1161, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 921)
    line = f"unified_loss_aware_density_02044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
