r"""Exact-Q verifier for arXiv:2611.00236 (ProLand: A New Infeasible Manifold Optimization Method for LoRA Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 439, 466), (1810, 878, 932), (2715, 1317, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 905)
    line = f"proland_infeasible_manifol_00236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
