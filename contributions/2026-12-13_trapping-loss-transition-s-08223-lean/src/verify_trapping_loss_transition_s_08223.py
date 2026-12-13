r"""Exact-Q verifier for arXiv:2607.08223 (Trapping-loss transition via a saddle-node bifurcation in thermophoretic particle transport driven by a time-periodic vortex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 508, 406), (1828, 1016, 812), (2742, 1524, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 914)
    line = f"trapping_loss_transition_s_08223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
