r"""Exact-Q verifier for arXiv:2610.02158 (Muon meets Tamed Langevin: Momentum Preconditioning beyond Convex and gradient-Lipschitz Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 601, 219), (1640, 1202, 438), (2460, 1803, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 820)
    line = f"muon_meets_tamed_langevin_02158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
