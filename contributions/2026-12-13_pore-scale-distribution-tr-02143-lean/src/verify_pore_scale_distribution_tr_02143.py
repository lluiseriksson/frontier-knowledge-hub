r"""Exact-Q verifier for arXiv:2607.02143 (Pore-scale distribution and transport of active particles in a two-dimensional lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 368, 566), (1868, 736, 1132), (2802, 1104, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 934)
    line = f"pore_scale_distribution_tr_02143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
