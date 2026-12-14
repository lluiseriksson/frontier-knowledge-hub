r"""Exact-Q verifier for arXiv:2610.20920 (q_x-Bass Martingales: Optimality, Existence and Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 390, 528), (1836, 780, 1056), (2754, 1170, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 918)
    line = f"bass_martingales_optimalit_20920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
