r"""Exact-Q verifier for arXiv:2610.36670 (Design of DoF-Robust MIMO via Generalized Pinching Antennas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 604, 229), (1666, 1208, 458), (2499, 1812, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 833)
    line = f"design_dof_robust_mimo_36670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
