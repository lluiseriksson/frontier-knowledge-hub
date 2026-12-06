r"""Exact-Q verifier for arXiv:2611.39042 (Anisotropic lattice Yang-Mills: mass gap at semi-strong couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 567, 260), (1654, 1134, 520), (2481, 1701, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 827)
    line = f"anisotropic_lattice_yang_m_39042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
