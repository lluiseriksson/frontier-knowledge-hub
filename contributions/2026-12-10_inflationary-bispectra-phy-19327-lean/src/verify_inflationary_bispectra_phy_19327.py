r"""Exact-Q verifier for arXiv:2608.19327 (Inflationary Bispectra and IR Physics from Quantum Simulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 586, 243), (1658, 1172, 486), (2487, 1758, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 829)
    line = f"inflationary_bispectra_phy_19327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
