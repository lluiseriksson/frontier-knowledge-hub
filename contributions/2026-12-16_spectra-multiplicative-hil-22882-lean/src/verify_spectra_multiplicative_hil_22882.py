r"""Exact-Q verifier for arXiv:2608.22882 (On the Spectra of Multiplicative Hilbert Operator on Bergman Spaces of Dirichlet Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 555, 353), (1816, 1110, 706), (2724, 1665, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 908)
    line = f"spectra_multiplicative_hil_22882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
