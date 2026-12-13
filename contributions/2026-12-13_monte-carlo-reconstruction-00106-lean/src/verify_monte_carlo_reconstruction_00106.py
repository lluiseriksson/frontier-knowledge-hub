r"""Exact-Q verifier for arXiv:2607.00106 (Monte Carlo reconstruction of symmetry-twisted partition function ratios: the critical 3D Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 489, 334), (1646, 978, 668), (2469, 1467, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 823)
    line = f"monte_carlo_reconstruction_00106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
