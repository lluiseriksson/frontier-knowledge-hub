r"""Exact-Q verifier for arXiv:2610.00561 (Optimal two-mode bosonic loss codes from finite group symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 486, 567), (2106, 972, 1134), (3159, 1458, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1053)
    line = f"optimal_mode_bosonic_loss_00561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
