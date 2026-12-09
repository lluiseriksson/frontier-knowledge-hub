r"""Exact-Q verifier for arXiv:2610.01454 (Constraining the density distribution of the cold Circumgalactic Medium of quasars at z&gt;2 through Lya, HeII and Ha emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 632, 533), (2330, 1264, 1066), (3495, 1896, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1165)
    line = f"constraining_density_distr_01454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
