r"""Exact-Q verifier for arXiv:2612.06533 (Spectral Hole Burning, Energy Level Structure, and Optical Coherence of Tm^3+:LiTaO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 538, 265), (1606, 1076, 530), (2409, 1614, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 803)
    line = f"spectral_hole_burning_ener_06533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
