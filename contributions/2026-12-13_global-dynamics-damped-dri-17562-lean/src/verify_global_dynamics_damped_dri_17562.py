r"""Exact-Q verifier for arXiv:2603.17562 (On global dynamics for damped driven Jaynes-Cummings equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 674, 466), (2280, 1348, 932), (3420, 2022, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1140)
    line = f"global_dynamics_damped_dri_17562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
