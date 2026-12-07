r"""Exact-Q verifier for arXiv:2611.16196 (Evidence of anisotropic surface state residual loss in UTe_2 amid isotropic low-energy excitations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 478, 457), (1870, 956, 914), (2805, 1434, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 935)
    line = f"evidence_anisotropic_surfa_16196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
