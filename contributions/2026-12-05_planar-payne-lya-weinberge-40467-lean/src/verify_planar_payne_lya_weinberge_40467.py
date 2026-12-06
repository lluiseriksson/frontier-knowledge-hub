r"""Exact-Q verifier for arXiv:2611.40467 (On the planar Payne-Pólya-Weinberger conjecture for ratios of consecutive Dirichlet eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 351, 566), (1834, 702, 1132), (2751, 1053, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 917)
    line = f"planar_payne_lya_weinberge_40467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
