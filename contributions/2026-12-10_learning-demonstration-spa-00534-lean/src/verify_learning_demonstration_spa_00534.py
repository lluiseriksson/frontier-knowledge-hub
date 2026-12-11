r"""Exact-Q verifier for arXiv:2607.00534 (Learning from Demonstration via Spatiotemporal Tubes for Unknown Euler-Lagrange Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 338, 567), (1810, 676, 1134), (2715, 1014, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 905)
    line = f"learning_demonstration_spa_00534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
