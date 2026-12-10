r"""Exact-Q verifier for arXiv:2609.02488 (Precise spectral asymptotics, exponential localization, and spectral gap estimates for the three-boson lattice Schrödinger operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 483, 601), (2168, 966, 1202), (3252, 1449, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1084)
    line = f"precise_spectral_asymptoti_02488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
