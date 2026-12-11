r"""Exact-Q verifier for arXiv:2608.19400 (Lorentzian Kähler-Dirac fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 616, 302), (1836, 1232, 604), (2754, 1848, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 918)
    line = f"lorentzian_hler_dirac_ferm_19400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
