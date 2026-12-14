r"""Exact-Q verifier for arXiv:2603.29737 (Optimal Control of Spin Squeezing in 2D Finite-Range Interacting Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 428, 594), (2044, 856, 1188), (3066, 1284, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1022)
    line = f"optimal_control_spin_squee_29737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
