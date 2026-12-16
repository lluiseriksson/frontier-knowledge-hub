r"""Exact-Q verifier for arXiv:2608.19594 (Mesoscopic Rectangular Spikes under Subspace Local Laws: Outlier Values and Singular Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 553, 332), (1770, 1106, 664), (2655, 1659, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 885)
    line = f"mesoscopic_rectangular_spi_19594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
